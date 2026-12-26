#!/usr/bin/env python3
"""Verify storyboard images against paired script/lesson/poetic lines BEFORE spending Flow video credits.

Genre-aware multimodal vision gate (supports all 6 educational video presets, 16:9 and 9:16 safe zones,
and single or multiple character/apparatus reference sheets):
1. Time-of-day, scientific/historical accuracy, or pedagogical alignment vs. paired line
2. Weather / lighting / lab environment plausibility
3. Character / prop / apparatus consistency vs. optional reference sheet(s) + cross-shot continuity
4. Unwanted garbled AI text/watermarks and adequate negative space / 9:16 mobile safe zones

Exits 0 if all shots pass, 3 if any shot has a critical semantic or continuity mismatch.
"""
from __future__ import annotations

import argparse
import json
import mimetypes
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
        obj = json.loads(re.sub(r",\s*([}\]])", r"\1", s))
    if isinstance(obj, list) and obj and isinstance(obj[0], dict):
        obj = obj[0]
    if not isinstance(obj, dict):
        raise json.JSONDecodeError("Expected JSON object", s, 0)
    return obj


def generate_json_with_retry(client, types_mod, model: str, contents) -> dict:
    last_err: Exception | None = None
    for attempt in range(3):
        resp = client.models.generate_content(
            model=model,
            contents=contents,
            config=types_mod.GenerateContentConfig(
                response_mime_type="application/json",
                temperature=0.0 if attempt == 0 else 0.05,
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


def load_reference_parts(spec: dict, base_dir: Path, types_mod) -> list[tuple[str, object]]:
    refs: list[tuple[str, object]] = []
    if spec.get("character_ref"):
        p = (base_dir / spec["character_ref"]).resolve(strict=True)
        mime = mimetypes.guess_type(str(p))[0] or "image/jpeg"
        refs.append((p.name, types_mod.Part.from_bytes(data=p.read_bytes(), mime_type=mime)))
    for item in spec.get("character_refs", []) or []:
        if isinstance(item, dict):
            label = str(item.get("name") or item.get("path"))
            rel = item["path"]
        else:
            rel = str(item)
            label = Path(rel).stem
        p = (base_dir / rel).resolve(strict=True)
        mime = mimetypes.guess_type(str(p))[0] or "image/jpeg"
        refs.append((label, types_mod.Part.from_bytes(data=p.read_bytes(), mime_type=mime)))
    return refs


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--manifest",
        type=Path,
        required=True,
        help="JSON file: {\"genre\": \"optional\", \"aspect\": \"16:9|9:16\", \"character_ref\": \"optional.jpg\", \"character_refs\": [...], \"shots\": [{\"id\": \"01\", \"image\": \"shot_01.jpg\", \"line\": \"...\", \"intent\": \"...\"}]}",
    )
    parser.add_argument("--genre", type=str, choices=sorted(GENRE_PRESETS.keys()), default=None,
                        help="Override educational genre QA rubric (defaults to manifest 'genre' or 'general')")
    parser.add_argument("--aspect", type=str, choices=["16:9", "9:16"], default=None,
                        help="Override expected aspect ratio (defaults to manifest 'aspect' or genre preset)")
    parser.add_argument("--model", type=str, default="gemini-2.5-flash", help="Multimodal Gemini vision model")
    parser.add_argument("--env-file", type=Path, default=None, help="Optional .env path")
    parser.add_argument("--out-json", type=Path, default=None, help="Optional path to save semantic QA report")
    args = parser.parse_args()

    load_dotenv_if_present(args.env_file)
    api_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    if not api_key:
        print("ERROR: GEMINI_API_KEY is not set.", file=sys.stderr)
        return 2

    manifest_path = args.manifest.expanduser().resolve(strict=True)
    spec = json.loads(manifest_path.read_text(encoding="utf-8"))
    base_dir = manifest_path.parent

    genre_id = args.genre or spec.get("genre") or "general"
    preset = get_genre_preset(genre_id)
    aspect = args.aspect or spec.get("aspect") or preset["aspect"]

    from google import genai
    from google.genai import types

    client = genai.Client(api_key=api_key)
    ref_parts = load_reference_parts(spec, base_dir, types)

    results = []
    all_passed = True
    shots_list = spec.get("shots", [])
    prev_img_part = None
    prev_shot = None

    for shot in shots_list:
        img_path = (base_dir / shot["image"]).resolve(strict=True)
        img_mime = mimetypes.guess_type(str(img_path))[0] or "image/jpeg"
        img_part = types.Part.from_bytes(data=img_path.read_bytes(), mime_type=img_mime)

        parts = []
        ref_note = ""
        if ref_parts:
            for label, r_part in ref_parts:
                parts.append(f"Reference Identity / Apparatus Sheet ({label}):")
                parts.append(r_part)
            ref_note = (
                "Strictly verify recurring character/subject/apparatus consistency against the supplied Reference Sheet(s) "
                "whenever that character or apparatus appears in this shot."
            )

        continuity_note = ""
        if prev_img_part is not None and prev_shot is not None:
            parts.append(f"Previous Shot ({prev_shot.get('id')}) for Cross-Shot Action & Spatial Continuity:")
            parts.append(prev_img_part)
            continuity_note = (
                f"- Previous shot ({prev_shot.get('id')}) exit state: {prev_shot.get('exit_state_to_next', 'unspecified')}\n"
                f"- Current shot entry state: {shot.get('entry_state_from_prev', 'unspecified')}\n"
                f"- Expected spatial transition: {shot.get('spatial_transition_logic', 'unspecified')}\n"
                "Verify whether the visual transition from Previous Shot to Current Shot maintains natural physical/apparatus continuity, "
                "eyeline/wardrobe consistency, and motivated spatial progression."
            )

        parts.append("Current Storyboard Shot Image to Evaluate:")
        parts.append(img_part)
        parts.append(
            f"""You are a strict educational film director & visual continuity QA reviewer.
Genre Preset: {preset['id']} ({preset['display_name']})
Expected Aspect Ratio: {aspect}
Genre Visual & Safe-Zone Rule: {preset['negative_space_guidance']}
Genre QA Rubric: {preset['qa_rubric']}

Evaluate whether this storyboard image faithfully aligns with its paired script/lesson/poetic line:
- Shot ID: {shot.get('id')}
- Paired line: {shot.get('line')}
- Pedagogical / vernacular meaning: {shot.get('vernacular_translation', '')}
- Creative / QA intent: {shot.get('intent', '')}
{ref_note}
{continuity_note}

Return ONLY valid JSON matching this schema:
{{
  "shot_id": "{shot.get('id')}",
  "genre": "{preset['id']}",
  "line": "{shot.get('line')}",
  "semantic_pass": true or false,
  "time_of_day_match": true or false,
  "weather_mood_match": true or false,
  "character_consistency_match": true or false or null,
  "action_continuity_match": true or false or null,
  "negative_space_and_no_text": true or false,
  "issues": [
    {{
      "category": "time_of_day" | "weather" | "semantic_accuracy" | "literal_imagery" | "character_consistency" | "action_continuity" | "safe_zone" | "text_artifact",
      "severity": "critical" | "minor",
      "detail": "concise description of the mismatch"
    }}
  ],
  "fix_suggestion": "concrete prompt adjustment if semantic_pass is false, else empty string"
}}

Fail (`semantic_pass: false`) on any critical scientific/historical/poetic contradiction, severe character/prop drift, or prominent garbled AI text."""
        )

        item = generate_json_with_retry(client, types, args.model, parts)
        results.append(item)
        if not item.get("semantic_pass"):
            all_passed = False
        prev_img_part = img_part
        prev_shot = shot

    summary = {"genre": preset["id"], "aspect": aspect, "all_passed": all_passed, "shots": results}
    if args.out_json:
        out_j = args.out_json.expanduser().resolve()
        out_j.parent.mkdir(parents=True, exist_ok=True)
        out_j.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")

    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0 if all_passed else 3


if __name__ == "__main__":
    sys.exit(main())
