#!/usr/bin/env python3
"""Compile a dramaturgy_plan.json into official Google Flow / Veo 3.1 / Omni prompts.

Supports all 6 educational video genres, 16:9 and 9:16 aspect ratios, horizontal/vertical
subtitle negative-space layouts, and full Google Flow / gflow-cli generation modes:
- i2v (single start-frame default, motion-only prompt without static re-description)
- start_end_frames (same-camera start + end frame interpolation; produces still_prompt + end_still_prompt)
- r2v (reference-to-video / ingredients conditioning with explicit per-reference role tags and @Character support)
- t2v (text-to-video full visual + motion prompt)
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path
from typing import Any

from genre_presets import GENRE_PRESETS, get_genre_preset


def parse_llm_json(text: str) -> dict:
    s = (text or "").strip()
    if s.startswith("```"):
        s = re.sub(r"^```(?:json)?\s*", "", s)
        s = re.sub(r"\s*```$", "", s)
    try:
        obj = json.loads(s)
    except json.JSONDecodeError:
        obj = json.loads(re.sub(r",\s*([}\]])", r"\1", s))
    if isinstance(obj, list) and obj and isinstance(obj[0], dict):
        obj = obj[0]
    if not isinstance(obj, dict):
        raise json.JSONDecodeError("Expected JSON object", s, 0)
    return obj


def generate_json_with_retry(client, types_mod, model: str, contents, temperature: float = 0.15) -> dict:
    last_err: Exception | None = None
    for attempt in range(3):
        resp = client.models.generate_content(
            model=model,
            contents=contents,
            config=types_mod.GenerateContentConfig(
                response_mime_type="application/json",
                temperature=temperature if attempt == 0 else 0.05,
            ),
        )
        try:
            return parse_llm_json(resp.text)
        except json.JSONDecodeError as exc:
            last_err = exc
    assert last_err is not None
    raise last_err


FLOW_VIDEO_MODELS = (
    "veo-lite",
    "veo-fast",
    "veo-quality",
    "veo-lite-lp",
    "omni-1.2-flash",
    "omni-1.2",
    "omni-flash",
)
OMNI_MODELS = {"omni-1.2-flash", "omni-1.2", "omni-flash"}
FLOW_MODES = ("i2v", "start_end_frames", "r2v", "t2v")
REF_CAPS = {
    "omni-1.2-flash": 7,
    "omni-1.2": 7,
    "omni-flash": 7,
    "veo-lite": 3,
    "veo-fast": 3,
    "veo-lite-lp": 3,
    "veo-quality": 0,
}


def load_dotenv_if_present(env_file: Path | None) -> None:
    candidates = [env_file] if env_file else [Path.cwd() / ".env", Path.home() / ".config/google-flow/.env"]
    for p in candidates:
        if p and p.is_file():
            for line in p.read_text(encoding="utf-8").splitlines():
                line = line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                k, v = line.split("=", 1)
                k = k.strip()
                v = v.strip().strip('"').strip("'")
                if k and k not in os.environ:
                    os.environ[k] = v


def validate_flow_options(
    flow_model: str,
    flow_mode: str,
    duration: int | None,
    resolution: str | None,
) -> str | None:
    if flow_mode == "r2v" and REF_CAPS.get(flow_model, 0) == 0:
        return f"Model '{flow_model}' does not support r2v (ingredients) mode; choose veo-lite, veo-fast, or omni-1.2-flash."
    if resolution is not None and flow_model not in OMNI_MODELS:
        return (
            f"--resolution '{resolution}' is only supported by Omni models ({', '.join(sorted(OMNI_MODELS))}); "
            f"passing --resolution on '{flow_model}' triggers gflow exit 11."
        )
    if duration is not None:
        if flow_model in ("omni-1.2-flash", "omni-1.2"):
            max_d = 10 if flow_mode == "start_end_frames" else 15
            if not (3 <= duration <= max_d):
                return f"Model '{flow_model}' in mode '{flow_mode}' requires --duration between 3 and {max_d}s (got {duration})."
        elif flow_model == "omni-flash":
            if duration not in (4, 6, 8, 10):
                return f"Model 'omni-flash' requires --duration in {{4, 6, 8, 10}} (got {duration})."
        else:
            if duration not in (4, 6, 8):
                return f"Veo 3.1 model '{flow_model}' only accepts --duration in {{4, 6, 8}} (or omit for 8s default; got {duration})."
    return None


def build_flow_params(
    flow_model: str,
    aspect: str,
    flow_mode: str,
    max_credits: int,
    duration: int | None,
    resolution: str | None,
    reference_entities: list[str],
    reference_entity_names: list[str],
) -> dict[str, Any]:
    cli_mode_map = {
        "i2v": "single_start_frame",
        "start_end_frames": "start_end_frames",
        "r2v": "reference_to_video",
        "t2v": "text_to_video",
    }
    params: dict[str, Any] = {
        "model": flow_model,
        "aspect": aspect,
        "flow_subcommand": "i2v" if flow_mode in ("i2v", "start_end_frames") else flow_mode,
        "mode": cli_mode_map[flow_mode],
        "count": 1,
        "max_credits": max_credits,
    }
    if duration is not None:
        params["duration"] = duration
    if resolution is not None:
        params["resolution"] = resolution
    if reference_entities:
        params["reference_entities"] = reference_entities
    if reference_entity_names:
        params["reference_entity_names"] = reference_entity_names
    return params


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dramaturgy", type=Path, help="Input dramaturgy_plan.json from plan_edu_storyboard.py or translate_classical_brief.py")
    parser.add_argument(
        "--genre",
        type=str,
        choices=sorted(GENRE_PRESETS.keys()),
        default=None,
        help="Educational video genre preset (defaults to plan JSON 'genre' or 'general')",
    )
    parser.add_argument("--aspect", type=str, choices=["16:9", "9:16"], default=None,
                        help="Video aspect ratio (defaults to plan JSON 'aspect' or genre preset)")
    parser.add_argument("--flow-model", type=str, choices=FLOW_VIDEO_MODELS, default=None,
                        help="Target Google Flow / gflow video model (defaults to genre preset or veo-lite)")
    parser.add_argument("--flow-mode", "--mode", dest="flow_mode", type=str, choices=FLOW_MODES, default=None,
                        help="Target Flow conditioning mode: i2v (default), start_end_frames, r2v, or t2v")
    parser.add_argument("--duration", type=int, default=None,
                        help="Optional clip duration in seconds (3..15 for omni-1.2-flash, 4/6/8/10 for omni-flash, 4/6/8 for Veo)")
    parser.add_argument("--resolution", type=str, choices=["360p", "720p"], default=None,
                        help="Optional Omni resolution ('360p' draft blocking or '720p'; omit for Veo models)")
    parser.add_argument("--max-credits", type=int, default=10,
                        help="Pre-submit --max-credits safety cap per video clip (default: 10)")
    parser.add_argument("--subtitle-layout", "--subtitle-mode", dest="subtitle_layout", type=str,
                        choices=["horizontal", "vertical"], default=None,
                        help="Subtitle negative-space layout (defaults to plan JSON 'subtitle_mode' or genre preset)")
    parser.add_argument(
        "--external-audio",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="Suppress Veo speech/music for external TTS+BGM post-mix (--external-audio, default) or allow native Flow dialogue/sound (--no-external-audio)",
    )
    parser.add_argument("--reference-entity", action="append", default=[],
                        help="Optional Flow Character entity UUID (repeatable, used in r2v/t2v)")
    parser.add_argument("--reference-entity-name", action="append", default=[],
                        help="Optional Flow Character display name for inline @Name tagging (repeatable)")
    parser.add_argument("--model", type=str, default=None,
                        help="Either a Flow video model alias (e.g. veo-lite, omni-1.2-flash) or Gemini compiler LLM (default: gemini-2.5-flash)")
    parser.add_argument("--llm-model", type=str, default="gemini-2.5-flash",
                        help="Gemini LLM used for prompt compilation (default: gemini-2.5-flash)")
    parser.add_argument("--env-file", type=Path, default=None, help="Optional .env path")
    parser.add_argument("--output", "-o", type=Path, required=True, help="Output compiled_flow_prompts.json path")
    args = parser.parse_args()

    src_path = args.dramaturgy.expanduser().resolve(strict=True)
    plan = json.loads(src_path.read_text(encoding="utf-8"))

    genre_id = args.genre or plan.get("genre") or "general"
    preset = get_genre_preset(genre_id)
    aspect = args.aspect or plan.get("aspect") or preset["aspect"]

    inferred_flow_model = args.flow_model
    llm_model = args.llm_model
    if args.model:
        if args.model in FLOW_VIDEO_MODELS and not inferred_flow_model:
            inferred_flow_model = args.model
        elif args.model.startswith("gemini-"):
            llm_model = args.model
        elif args.model not in FLOW_VIDEO_MODELS:
            print(
                f"ERROR: Unknown --model '{args.model}'. Expected one of {FLOW_VIDEO_MODELS} or a 'gemini-*' compiler model.",
                file=sys.stderr,
            )
            return 2

    flow_model = inferred_flow_model or preset.get("default_flow_model", "veo-lite")
    flow_mode = args.flow_mode or preset.get("default_flow_mode", "i2v")
    duration = args.duration if args.duration is not None else (
        preset.get("default_duration") if flow_model in OMNI_MODELS else None
    )
    subtitle_layout = args.subtitle_layout or plan.get("subtitle_mode") or preset["subtitle_mode"]

    err = validate_flow_options(flow_model, flow_mode, duration, args.resolution)
    if err:
        print(f"ERROR: {err}", file=sys.stderr)
        return 2

    load_dotenv_if_present(args.env_file)
    api_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    if not api_key:
        print("ERROR: GEMINI_API_KEY is not set.", file=sys.stderr)
        return 2

    from google import genai
    from google.genai import types

    client = genai.Client(api_key=api_key)
    audio_guard = (
        "no dialogue, no speech, no background music"
        if args.external_audio
        else "natural synchronized ambient sound (and clean spoken line only when explicitly specified in the shot)"
    )

    if subtitle_layout == "vertical":
        neg_instruction = (
            "clean soft-focus negative space on the shot's designated left or right third "
            "for vertical Traditional Chinese typography"
        )
    elif aspect == "9:16":
        neg_instruction = (
            "true 9:16 portrait composition with subject centered in the upper-middle sweet spot (15%-62% from top), "
            "keeping top 12%, bottom 22%, and right 14% uncluttered for mobile UI safe zones and horizontal captions"
        )
    else:
        neg_instruction = (
            "clean uncluttered lower-third negative space (bottom 20-24%), zero on-screen text"
        )

    char_tag_note = ""
    if args.reference_entity_name:
        tags = ", ".join(f"@{name}" for name in args.reference_entity_name)
        char_tag_note = f"- For r2v / t2v prompts involving recurring characters, reference saved Flow Character entities inline using {tags}."

    mode_specific_rule = {
        "i2v": (
            "- `flow_video_prompt` (also mirrored in `flow_i2v_prompt`) is for SINGLE START-FRAME I2V: "
            "DO NOT re-describe static wardrobe, face, or background already visible in `still_prompt`. "
            "Focus 100% on WHAT MOVES (one single-axis camera move + one continuous physical action + subtle physics + `Audio:` foley)."
        ),
        "start_end_frames": (
            "- Mode is `start_end_frames` (`-i start.jpg -e end.jpg`): keep the SAME camera viewpoint/lens between "
            "`still_prompt` (initial state) and `end_still_prompt` (target state) so interpolation does not warp across angle jumps. "
            "`flow_video_prompt` describes the smooth physical transformation from start state to end state."
        ),
        "r2v": (
            f"- Mode is `r2v` (Reference-to-Video ingredients, ref cap={REF_CAPS.get(flow_model, 3)}): "
            "`still_prompt` defines the reference/establishing anchor image(s), while `flow_video_prompt` explicitly states "
            "the role of each supplied reference image / @Character entity, the framing, one single-axis camera move, "
            "one continuous action, and `Audio:` cues."
        ),
        "t2v": (
            "- Mode is `t2v` (Text-to-Video without start frame): `flow_video_prompt` must contain the complete front-loaded "
            "6-part visual + motion + lighting + negative-space + `Audio:` blueprint."
        ),
    }[flow_mode]

    base_params = build_flow_params(
        flow_model=flow_model,
        aspect=aspect,
        flow_mode=flow_mode,
        max_credits=args.max_credits,
        duration=duration,
        resolution=args.resolution,
        reference_entities=args.reference_entity,
        reference_entity_names=args.reference_entity_name,
    )

    prompt = f"""You are a Google Flow, Veo 3.1, and Omni cinematography prompt compiler.
Convert the following dramaturgy/storyboard plan into strictly compliant Google Flow prompts.

Genre Preset: {preset['id']} ({preset['display_name']})
Target Aspect Ratio: {aspect}
Target Flow Video Model: {flow_model}
Target Flow Mode: {flow_mode}
Subtitle Layout & Safe-Zone Rule: {neg_instruction}
Genre Visual Guidance: {preset['negative_space_guidance']}

OFFICIAL GOOGLE FLOW / VEO 3.1 PROMPT GRAMMAR RULES:
1. Front-load every prompt (earlier words carry highest weight; write active cinematic prose, never keyword soup).
2. `still_prompt` (for Nano Banana `t2i` / `i2i`, aspect {aspect}):
   - Full visual blueprint: [Shot scale & angle] + [Subject / apparatus / historical anchor] + [Exact entry state & props] + [Environment & lighting] + [Optical grounding] + [{neg_instruction}].
   - Explicitly avoid all `literal_cliche_traps`. Zero text, zero formulas, zero watermarks inside the image.
3. Video prompt rules:
   - Choose AT MOST ONE single-axis active-verb camera move per clip (`Static locked-off camera`, `Camera slowly pushes in`, `Camera gently pulls back`, `Camera executes a slow horizontal pan right/left`, `Subtle slow tilt upward`, `Camera tracks smoothly alongside`). Never stack conflicting camera axes.
   - Describe ONE continuous, physically motivated action bridging `entry_state_from_prev` -> `exit_state_to_next`.
   - NEVER include the words "subtitles" or "captions" (e.g., never write "reserved for subtitles") inside `flow_video_prompt`, because video models attend to the word "subtitles" and hallucinate fake burnt-in captions! Describe negative space purely optically ("calm uncluttered lower frame, no on-screen text").
   - End with an explicit `Audio: ...` section naming concrete acoustic foley & environmental textures, ending with `{audio_guard}`.
{mode_specific_rule}
{char_tag_note}

Input Plan JSON:
{json.dumps(plan, ensure_ascii=False, indent=2)}

Return ONLY valid JSON matching this schema:
{{
  "title": "{plan.get('title', '')}",
  "genre": "{preset['id']}",
  "aspect": "{aspect}",
  "subtitle_layout": "{subtitle_layout}",
  "external_audio": {str(args.external_audio).lower()},
  "shots": [
    {{
      "id": "01",
      "speaker": "optional speaker or step label from input plan, else empty string",
      "source_line": "...",
      "secondary_line": "optional bilingual secondary line from input plan, else empty string",
      "vernacular_translation": "...",
      "camera_move": "single chosen camera vocabulary term",
      "still_prompt": "complete English {aspect} storyboard still prompt",
      "end_still_prompt": "complete English {aspect} end-frame still prompt ONLY when mode is start_end_frames or input shot defines end_still_prompt_seed, else empty string",
      "flow_video_prompt": "mode-compliant Google Flow video prompt ending with Audio: ...",
      "flow_i2v_prompt": "same string as flow_video_prompt for backward-compatible i2v runners",
      "entry_state_from_prev": "...",
      "exit_state_to_next": "...",
      "spatial_transition_logic": "...",
      "semantic_qa_intent": "..."
    }}
  ]
}}"""

    compiled = generate_json_with_retry(client, types, llm_model, prompt, temperature=0.15)
    compiled["genre"] = preset["id"]
    compiled["aspect"] = aspect
    compiled["subtitle_layout"] = subtitle_layout
    compiled["external_audio"] = args.external_audio

    for shot in compiled.get("shots", []):
        vid_prompt = shot.get("flow_video_prompt") or shot.get("flow_i2v_prompt") or ""
        vid_prompt = re.sub(
            r",?\s*(?:clean\s+|ample\s+)?(?:lower[- ]third|negative\s+space[^,.]*)(?:\s+zone)?\s+(?:reserved\s+)?for\s+(?:[a-z0-9:-]+\s+)*(?:subtitles|captions)",
            ", uncluttered lower frame, no on-screen text",
            vid_prompt,
            flags=re.IGNORECASE,
        )
        vid_prompt = re.sub(r"\b(?:subtitles|captions)\b", "negative space", vid_prompt, flags=re.IGNORECASE)
        shot["flow_video_prompt"] = vid_prompt
        shot["flow_i2v_prompt"] = vid_prompt
        shot_params = dict(base_params)
        if shot.get("end_still_prompt") and flow_mode in ("i2v", "start_end_frames"):
            shot_params["mode"] = "start_end_frames"
        shot["flow_params"] = shot_params

    out_path = args.output.expanduser().resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(compiled, ensure_ascii=False, indent=2), encoding="utf-8")
    print(
        json.dumps(
            {
                "status": "ok",
                "genre": preset["id"],
                "aspect": aspect,
                "flow_model": flow_model,
                "flow_mode": flow_mode,
                "external_audio": args.external_audio,
                "output": str(out_path),
                "shots": len(compiled.get("shots", [])),
            },
            ensure_ascii=False,
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
