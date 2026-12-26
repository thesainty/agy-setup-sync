#!/usr/bin/env python3
"""Translate Classical Chinese (文言文 / 古詩詞) into vernacular meaning and natural cinema dramaturgy.

Prevents stiff, literal keyword-collage visuals by unpacking:
1. Accurate Traditional Chinese vernacular translation (白話深譯)
2. Historical allusions, metaphors, and implicit time/weather/space cues (典故與抽象意象拆解)
3. De-staged, physically natural film actions and emotional arc (去擺拍自然動作設計)
4. Literal-cliché traps to avoid (直譯穿幫警告)
5. Ready-to-use storyboard + motion prompt seeds and semantic QA intents
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from pathlib import Path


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
    parser.add_argument("--title", type=str, required=True, help="Work title (e.g. 山居秋暝)")
    parser.add_argument("--author", type=str, default="", help="Author & era (e.g. 唐・王維)")
    parser.add_argument("--text", type=str, required=True, help="Full classical Chinese source text")
    parser.add_argument("--shots", type=int, default=6, help="Target number of visual shots")
    parser.add_argument("--genre", type=str, default="classical-poetry",
                        help="Genre tag stored in plan JSON (default: classical-poetry)")
    parser.add_argument("--aspect", type=str, choices=["16:9", "9:16"], default="16:9",
                        help="Target video aspect ratio (default: 16:9)")
    parser.add_argument("--subtitle-mode", type=str, choices=["vertical", "horizontal"], default=None,
                        help="Subtitle layout mode (default: vertical for 16:9 classical-poetry, horizontal for 9:16)")
    parser.add_argument("--model", type=str, default="gemini-2.5-flash", help="Gemini model for literary analysis")
    parser.add_argument("--env-file", type=Path, default=None, help="Optional .env path")
    parser.add_argument("--output", "-o", type=Path, required=True, help="Output dramaturgy JSON path")
    args = parser.parse_args()

    load_dotenv_if_present(args.env_file)
    api_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    if not api_key:
        print("ERROR: GEMINI_API_KEY is not set.", file=sys.stderr)
        return 2

    subtitle_mode = args.subtitle_mode or ("horizontal" if args.aspect == "9:16" else "vertical")
    neg_space_spec = (
        "left | right (alternating clean negative space for vertical Traditional Chinese columns)"
        if subtitle_mode == "vertical"
        else "lower_third (or lower_middle_9_16_safe for 9:16 mobile safe zones)"
    )

    from google import genai
    from google.genai import types

    client = genai.Client(api_key=api_key)
    prompt = f"""You are a master Classical Chinese literature scholar AND award-winning historical film director.
Analyze the following Classical Chinese work BEFORE any image or video generation begins, so the resulting film feels deeply natural, historically authentic, and emotionally lived-in—NEVER like stiff, posed literal keyword illustrations.

Title: {args.title}
Author/Era: {args.author}
Aspect Ratio: {args.aspect}
Subtitle Layout: {subtitle_mode}
Target Shot Count: {args.shots}
Source Text:
{args.text}

Return ONLY valid JSON matching this exact schema (use Traditional Chinese for literary fields, concise cinematic English for prompt seeds):
{{
  "genre": "{args.genre}",
  "aspect": "{args.aspect}",
  "subtitle_mode": "{subtitle_mode}",
  "title": "{args.title}",
  "author": "{args.author}",
  "historical_context": "concise historical/emotional background in Traditional Chinese",
  "overall_vernacular_translation": "complete, fluent, accurate Traditional Chinese vernacular translation of the entire piece",
  "character_identity_guidance": "if a recurring protagonist appears, define grounded age, expression, wardrobe, props, and lived-in physical details",
  "shots": [
    {{
      "id": "01",
      "source_line": "exact classical Chinese clause(s) for this shot",
      "vernacular_translation": "accurate modern Traditional Chinese translation of this clause",
      "metaphor_and_subtext": "unpack abstract metaphors, allusions, and implicit time-of-day / weather / spatial cues",
      "literal_cliche_traps": ["what stiff or overly literal visual clichés to AVOID"],
      "time_of_day": "exact time of day (e.g., overcast dusk right after rain, dark rainy night, golden dawn)",
      "weather_and_atmosphere": "concrete physical weather, light quality, and ambient sound",
      "shot_scale": "macro | close-up | medium | wide | epic wide",
      "negative_space_side": "{neg_space_spec}",
      "natural_cinema_action": "lived-in, unposed human/environmental action with micro-expressions, weight, and physical cause-and-effect",
      "entry_state_from_prev": "exact physical posture, hand/prop state, wetness/lighting, and eyeline carried over from the previous shot (or opening beat for Shot 01)",
      "exit_state_to_next": "exact physical beat, gaze direction, or environmental cue that motivates the cut into the next shot",
      "spatial_transition_logic": "same_location_cut | motivated_action_cut | match_cut | time_passage_dissolve — explain how the viewer smoothly follows the protagonist from the previous space to this space without jarring teleportation",
      "still_prompt_seed": "photorealistic 35mm {args.aspect} cinema still prompt seed in English reflecting the unpacked meaning and exact continuity state (not stiff literal clichés, zero text)",
      "motion_prompt_seed": "restrained, physically plausible single-start-frame Flow I2V motion prompt in English that executes the continuous physical action from entry_state toward exit_state + native ambience (no speech, no text)",
      "semantic_qa_intent": "concise visual and action-continuity verification criteria for verify_storyboard_semantics.py"
    }}
  ]
}}"""

    data = generate_json_with_retry(client, types, args.model, prompt, temperature=0.2)
    data.setdefault("genre", args.genre)
    data.setdefault("aspect", args.aspect)
    data.setdefault("subtitle_mode", subtitle_mode)
    out_path = args.output.expanduser().resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "output": str(out_path), "shots": len(data.get("shots", []))}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
