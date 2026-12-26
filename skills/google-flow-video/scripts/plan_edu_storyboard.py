#!/usr/bin/env python3
"""Plan a genre-aware educational video storyboard and dramaturgy ledger across all 6 presets.

Supports:
- stem-explainer
- history-doc
- language-dialogue
- micro-lesson-vertical (9:16)
- howto-lab-demo
- classical-poetry

Outputs a structured dramaturgy_plan.json compatible with compile_flow_prompts.py,
verify_storyboard_semantics.py, and verify_video_clips.py.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path

from genre_presets import GENRE_PRESETS, get_genre_preset


def parse_llm_json(text: str) -> dict:
    s = (text or "").strip()
    if s.startswith("```"):
        s = re.sub(r"^```(?:json)?\s*", "", s)
        s = re.sub(r"\s*```$", "", s)
    try:
        obj = json.loads(s)
    except json.JSONDecodeError:
        s_clean = re.sub(r",\s*([}\]])", r"\1", s)
        obj = json.loads(s_clean)
    if isinstance(obj, list) and obj and isinstance(obj[0], dict):
        obj = obj[0]
    if not isinstance(obj, dict):
        raise json.JSONDecodeError("Expected JSON object", s, 0)
    return obj


def generate_json_with_retry(client, types_mod, model: str, contents, temperature: float = 0.2) -> dict:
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


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--genre", type=str, required=True, choices=sorted(GENRE_PRESETS.keys()),
                        help="Educational video genre preset")
    parser.add_argument("--title", type=str, required=True, help="Lesson or film title")
    parser.add_argument("--subtitle", type=str, default="", help="Optional author, era, or unit subtitle")
    parser.add_argument("--text", type=str, default="", help="Lesson script, dialogue lines, or source text")
    parser.add_argument("--text-file", type=Path, default=None, help="UTF-8 file containing lesson script or source text")
    parser.add_argument("--shots", type=int, default=4, help="Target number of generated video shots (default: 4)")
    parser.add_argument("--aspect", type=str, choices=["16:9", "9:16"], default=None,
                        help="Override preset aspect ratio (default: preset's canonical aspect)")
    parser.add_argument("--bilingual", action=argparse.BooleanOptionalAction, default=None,
                        help="Include secondary_line bilingual captions (default: preset recommendation)")
    parser.add_argument("--model", type=str, default="gemini-2.5-flash", help="Gemini model for storyboard planning")
    parser.add_argument("--env-file", type=Path, default=None, help="Optional .env path")
    parser.add_argument("--output", "-o", type=Path, required=True, help="Output dramaturgy_plan.json path")
    args = parser.parse_args()

    preset = get_genre_preset(args.genre)
    aspect = args.aspect or preset["aspect"]
    bilingual = preset["bilingual_recommended"] if args.bilingual is None else args.bilingual
    subtitle_mode = preset["subtitle_mode"]

    source_text = args.text
    if args.text_file:
        source_text = args.text_file.expanduser().resolve(strict=True).read_text(encoding="utf-8").strip()
    if not source_text:
        print("ERROR: Provide --text or --text-file.", file=sys.stderr)
        return 2

    load_dotenv_if_present(args.env_file)
    api_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    if not api_key:
        print("ERROR: GEMINI_API_KEY is not set.", file=sys.stderr)
        return 2

    from google import genai
    from google.genai import types

    client = genai.Client(api_key=api_key)
    neg_rule = (
        "left | right (alternating clean negative space for vertical Traditional Chinese columns)"
        if subtitle_mode == "vertical"
        else (
            "lower_middle_9_16_safe (keep top 12%, bottom 22%, right 14% uncluttered)"
            if aspect == "9:16"
            else "lower_third (keep bottom 20-24% uncluttered for horizontal captions)"
        )
    )

    prompt = f"""You are an award-winning educational film director and instructional designer.
Plan a {args.shots}-shot storyboard and cross-shot continuity ledger for the following educational video.

Genre Preset: {preset['id']} — {preset['display_name']}
Aspect Ratio: {aspect}
Subtitle Layout: {subtitle_mode} (backdrop: {preset['subtitle_backdrop']}, bilingual={bilingual})
Genre Visual & Negative-Space Rule: {preset['negative_space_guidance']}
Genre QA Rubric: {preset['qa_rubric']}
Title: {args.title}
Subtitle/Author/Unit: {args.subtitle}
Source Script / Brief:
{source_text}

CRITICAL RULES:
1. If Classical Chinese appears, translate accurately into modern Traditional Chinese vernacular and unpack abstract metaphors into grounded physical reality.
2. Design physically motivated, natural actions (no stiff posed portraits, no floating garbled AI text/labels/formulas inside raw images).
3. Enforce strict cross-shot physical, tool/prop, wardrobe, and eyeline continuity across all {args.shots} shots (`entry_state_from_prev` -> `exit_state_to_next`).
4. Vary shot scales rhythmically ({", ".join(preset["shot_rhythm"])}) so cuts feel cinematic and pedagogically clear.

Return ONLY valid JSON matching this exact schema:
{{
  "genre": "{preset['id']}",
  "aspect": "{aspect}",
  "subtitle_mode": "{subtitle_mode}",
  "subtitle_backdrop": "{preset['subtitle_backdrop']}",
  "title": "{args.title}",
  "author": "{args.subtitle}",
  "pedagogical_goal": "concise learning objective in Traditional Chinese",
  "overall_vernacular_translation": "complete modern summary or vernacular translation in Traditional Chinese",
  "character_identity_guidance": "recurring speaker/instructor/protagonist/workbench anchor details (face, outfit, props, lighting)",
  "shots": [
    {{
      "id": "01",
      "speaker": "speaker name or step badge (e.g. 'Alex', 'Step 1', or '' if single narrator)",
      "source_line": "exact primary spoken/display line for this shot",
      "secondary_line": "bilingual translation or key scientific term subtitle if bilingual={str(bilingual).lower()}, else empty string",
      "vernacular_translation": "plain Traditional Chinese pedagogical explanation or vernacular meaning",
      "metaphor_and_subtext": "scientific principle, historical detail, dialogue beat, or poetic subtext depicted visually",
      "literal_cliche_traps": ["concrete visual errors, anachronisms, or AI-text traps to AVOID"],
      "time_of_day": "exact lighting / time of day",
      "weather_and_atmosphere": "physical environment, optical mood, and realistic acoustic ambience",
      "shot_scale": "macro | close-up | medium | two-shot | wide",
      "negative_space_side": "{neg_rule}",
      "natural_cinema_action": "single continuous physical/optical action with clear cause and effect",
      "entry_state_from_prev": "exact physical/apparatus/posture state entering this shot",
      "exit_state_to_next": "exact physical/apparatus/posture state motivating the cut to the next shot",
      "spatial_transition_logic": "same_location_cut | motivated_action_cut | shot_reverse_shot | match_cut | time_passage_dissolve",
      "still_prompt_seed": "complete English {aspect} cinema/educational still prompt seed with negative space and zero text",
      "end_still_prompt_seed": "optional end-frame English prompt seed ONLY when same-camera state change benefits from start+end frames, else empty string",
      "motion_prompt_seed": "single-action English motion prompt seed with realistic physics and foley cues",
      "semantic_qa_intent": "strict verification checklist for verify_storyboard_semantics.py"
    }}
  ]
}}"""

    data = generate_json_with_retry(client, types, args.model, prompt, temperature=0.2)
    data.setdefault("genre", preset["id"])
    data.setdefault("aspect", aspect)
    data.setdefault("subtitle_mode", subtitle_mode)
    out_path = args.output.expanduser().resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(
        json.dumps(
            {
                "status": "ok",
                "genre": preset["id"],
                "aspect": aspect,
                "output": str(out_path),
                "shots": len(data.get("shots", [])),
            },
            ensure_ascii=False,
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
