#!/usr/bin/env python3
"""Verify generated video clips' keyframes against paired script/lesson/poetic lines and cut boundaries BEFORE assembly.

Extracts aspect-preserving entry, mid, and exit frames from each generated MP4 clip (using the exact
trim window planned for timeline.json, supporting both 16:9 and 9:16 without distortion), builds a
3-panel temporal strip per clip, and checks with Gemini vision:
1. Semantic & pedagogical/literary fidelity across actual generated motion (entry -> mid -> exit)
2. Within-clip character/prop/apparatus/physics stability (no face swap, warping, or stray text)
3. Cut-boundary coherence between Clip N's exit frame and Clip N+1's entry frame

Exits 0 if all clips pass, 3 if any clip has a critical mismatch (blocking final assembly).
"""
from __future__ import annotations

import argparse
import json
import mimetypes
import os
import re
import subprocess
import sys
import tempfile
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


def extract_triptych(video: Path, start: float, duration: float, out_jpg: Path, exit_jpg: Path) -> None:
    t_entry = start + min(0.25, duration * 0.1)
    t_mid = start + duration * 0.5
    t_exit = start + max(duration - 0.25, duration * 0.85)
    with tempfile.TemporaryDirectory() as td:
        frames = []
        for idx, t in enumerate((t_entry, t_mid, t_exit)):
            fp = Path(td) / f"f{idx}.jpg"
            # Preserve true aspect ratio (640x360 for 16:9, 270x480 for 9:16 when height=480)
            subprocess.run(
                [
                    "ffmpeg", "-y", "-v", "error", "-ss", f"{t:.3f}", "-i", str(video),
                    "-frames:v", "1", "-vf", "scale=-2:480:flags=lanczos", str(fp),
                ],
                check=True,
            )
            frames.append(fp)
        exit_jpg.write_bytes(frames[2].read_bytes())
        subprocess.run(
            [
                "ffmpeg", "-y", "-v", "error",
                "-i", str(frames[0]), "-i", str(frames[1]), "-i", str(frames[2]),
                "-filter_complex",
                "[0:v]pad=iw+12:ih:0:0:color=black[p0];[1:v]pad=iw+12:ih:0:0:color=black[p1];[p0][p1][2:v]hstack=inputs=3",
                str(out_jpg),
            ],
            check=True,
        )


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
        help="JSON: {\"genre\": \"optional\", \"aspect\": \"16:9|9:16\", \"character_ref\": \"optional.jpg\", \"character_refs\": [...], \"clips\": [{\"id\": \"01\", \"video\": \"shot_01.mp4\", \"start\": 0.0, \"duration\": 7.0, \"line\": \"...\", \"vernacular_translation\": \"...\"}]}",
    )
    parser.add_argument("--genre", type=str, choices=sorted(GENRE_PRESETS.keys()), default=None,
                        help="Override educational genre QA rubric (defaults to manifest 'genre' or 'general')")
    parser.add_argument("--aspect", type=str, choices=["16:9", "9:16"], default=None,
                        help="Override expected aspect ratio (defaults to manifest 'aspect' or genre preset)")
    parser.add_argument("--model", type=str, default="gemini-2.5-flash", help="Multimodal Gemini vision model")
    parser.add_argument("--env-file", type=Path, default=None, help="Optional .env path")
    parser.add_argument("--out-json", type=Path, default=None, help="Optional path to save clip QA report")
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
    prev_exit_bytes: bytes | None = None
    prev_id: str | None = None

    with tempfile.TemporaryDirectory(prefix="gflow_clip_qa_") as td:
        td_path = Path(td)
        for clip in spec.get("clips", []):
            cid = str(clip["id"])
            vid_path = (base_dir / clip["video"]).resolve(strict=True)
            start = float(clip.get("start", 0.0))
            duration = float(clip.get("duration", 7.0))
            trip_jpg = td_path / f"trip_{cid}.jpg"
            exit_jpg = td_path / f"exit_{cid}.jpg"
            extract_triptych(vid_path, start, duration, trip_jpg, exit_jpg)

            parts = []
            for label, r_part in ref_parts:
                parts.append(f"Reference Identity / Apparatus Sheet ({label}):")
                parts.append(r_part)

            cut_note = ""
            if prev_exit_bytes is not None:
                trans_type = str(clip.get("transition", "cut"))
                parts.append(f"Previous Clip ({prev_id}) EXIT Frame (immediately before the {trans_type} transition into Clip {cid}):")
                parts.append(types.Part.from_bytes(data=prev_exit_bytes, mime_type="image/jpeg"))
                cut_note = (
                    f"Planned transition from Clip {prev_id} to Clip {cid}: `{trans_type}`. "
                    f"Compare Previous Clip ({prev_id}) EXIT Frame with the LEFT (entry) panel of Clip {cid} to verify "
                    f"believable editorial continuity (continuous space/eyeline/apparatus for same-scene cuts; "
                    f"motivated progression for dissolves or fadeblack)."
                )

            parts.append(f"Clip {cid} 3-Panel Temporal Triptych Composite (3 individual {aspect} keyframes separated by black vertical dividers: LEFT=entry, CENTER=mid, RIGHT=exit):")
            parts.append(types.Part.from_bytes(data=trip_jpg.read_bytes(), mime_type="image/jpeg"))
            parts.append(
                f"""You are a strict educational film editor & visual continuity reviewer inspecting an ACTUAL generated AI video clip BEFORE final assembly.
IMPORTANT: The attached image is a 3-panel horizontal composite strip combining THREE individual `{aspect}` keyframes separated by black vertical bars. Judge each individual panel's `{aspect}` framing (do NOT mistake the combined width of the 3-panel strip for the clip's aspect ratio).
Genre Preset: {preset['id']} ({preset['display_name']})
Expected Aspect Ratio: {aspect}
Genre QA Rubric: {preset['qa_rubric']}
Clip ID: {cid}
Paired Script / Lesson / Poetic Line: {clip.get('line', '')}
Pedagogical / Vernacular Meaning: {clip.get('vernacular_translation', '')}
{cut_note}

Return ONLY valid JSON:
{{
  "clip_id": "{cid}",
  "genre": "{preset['id']}",
  "line": "{clip.get('line', '')}",
  "clip_pass": true or false,
  "motion_semantic_match": true or false,
  "within_clip_stability": true or false,
  "cut_boundary_match": true or false or null,
  "issues": [
    {{
      "category": "semantic_mismatch" | "poetry_mismatch" | "character_drift" | "prop_glitch" | "cut_jump" | "text_artifact",
      "severity": "critical" | "minor",
      "detail": "concise description of what drifted, warped, or contradicted the script"
    }}
  ],
  "recommended_action": "keep" | "trim_end" | "reshoot"
}}

CRITICAL: Carefully inspect the bottom 25% and corners of EVERY panel (LEFT, CENTER, RIGHT) for hallucinated AI burnt-in subtitles, translucent caption bars, or gibberish English/Chinese lettering; if ANY hallucinated subtitle bar or garbled text appears in the raw clip, set `clip_pass: false`, `within_clip_stability: false`, add a `critical` `text_artifact` issue, and set `recommended_action: "reshoot"`."""
            )

            item = generate_json_with_retry(client, types, args.model, parts)
            results.append(item)
            if not item.get("clip_pass"):
                all_passed = False
            prev_exit_bytes = exit_jpg.read_bytes()
            prev_id = cid

    summary = {"genre": preset["id"], "aspect": aspect, "all_passed": all_passed, "clips": results}
    if args.out_json:
        out_j = args.out_json.expanduser().resolve()
        out_j.parent.mkdir(parents=True, exist_ok=True)
        out_j.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")

    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0 if all_passed else 3


if __name__ == "__main__":
    sys.exit(main())
