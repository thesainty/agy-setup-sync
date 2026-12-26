#!/usr/bin/env python3
"""Verify TTS narration/dialogue accuracy and extract exact per-line timestamps across all genres.

Uses Gemini multimodal audio understanding (google-genai) to:
1. Transcribe verbatim what was actually spoken in the audio file (Mandarin, English, or bilingual).
2. Detect omissions, extra words, mispronunciations, wrong tones, or audio glitches vs. canonical lines.
3. Measure exact start_sec / end_sec for each canonical line.
4. Auto-sync subtitle cue windows in timeline.json with automatic adjacent-cue clamping (fail-loud if accuracy_pass is False).
"""
from __future__ import annotations

import argparse
import json
import mimetypes
import os
import re
import sys
from pathlib import Path
from typing import Any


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


def parse_llm_json(text: str) -> dict[str, Any]:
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


def normalize_key(text: str) -> str:
    return re.sub(r"[\s，。、；：！？,.;:!?「」『』《》〈〉（）()\"'—…·・\-]", "", text).lower()


def clamp_adjacent_cues(subtitles: list[dict[str, Any]], min_gap: float = 0.06) -> int:
    """Prevent back-to-back horizontal or same-column cues from overlapping after padding."""
    clamped = 0
    indexed = sorted(enumerate(subtitles), key=lambda kv: (float(kv[1].get("start", 0.0)), kv[0]))
    for pos in range(len(indexed) - 1):
        _, cur = indexed[pos]
        _, nxt = indexed[pos + 1]
        cur_mode = cur.get("mode", "horizontal")
        nxt_mode = nxt.get("mode", "horizontal")
        if cur_mode == "vertical" and nxt_mode == "vertical":
            if cur.get("align", "left") == nxt.get("align", "left") and int(cur.get("column_index", 0)) != int(nxt.get("column_index", 0)):
                continue
        cur_st = float(cur.get("start", 0.0))
        cur_en = float(cur.get("end", 0.0))
        nxt_st = float(nxt.get("start", 0.0))
        if cur_st < nxt_st and cur_en > nxt_st - min_gap:
            new_end = round(max(cur_st + 0.15, nxt_st - min_gap), 2)
            if new_end < cur_en:
                cur["end"] = new_end
                clamped += 1
    return clamped


def align_timeline_subtitles(
    subtitles: list[dict[str, Any]],
    segments: list[dict[str, Any]],
    lead_in: float = 0.12,
    tail_pad: float = 0.28,
    min_gap: float = 0.06,
    start_offset: float = 0.0,
) -> tuple[int, int]:
    """Sequentially align subtitle cues to measured segments (offset by narration.start_offset) and clamp adjacent boundaries."""
    seg_entries = [
        (idx, str(s.get("line", "")).strip(), normalize_key(str(s.get("line", ""))), s)
        for idx, s in enumerate(segments)
    ]
    consumed: set[int] = set()
    cursor = 0
    updated = 0

    for sub in subtitles:
        candidates = [
            str(sub.get("spoken_text", "")).strip(),
            str(sub.get("text", "")).strip(),
        ]
        matched_seg: dict[str, Any] | None = None
        matched_idx: int | None = None

        # Pass 1: sequential forward search from cursor across unconsumed segments (handles repeated lines!)
        for cand in candidates:
            if not cand:
                continue
            nk = normalize_key(cand)
            for idx, raw_line, norm_line, seg in seg_entries[cursor:]:
                if idx in consumed:
                    continue
                if cand == raw_line or (nk and nk == norm_line):
                    matched_seg = seg
                    matched_idx = idx
                    break
            if matched_seg is not None:
                break

        # Pass 2: fallback search across earlier unconsumed segments if timeline order differs
        if matched_seg is None:
            for cand in candidates:
                if not cand:
                    continue
                nk = normalize_key(cand)
                for idx, raw_line, norm_line, seg in seg_entries:
                    if idx in consumed:
                        continue
                    if cand == raw_line or (nk and nk == norm_line):
                        matched_seg = seg
                        matched_idx = idx
                        break
                if matched_seg is not None:
                    break

        # Pass 3: last-resort match even if already consumed (e.g. split visual cue covering same spoken line)
        if matched_seg is None:
            for cand in candidates:
                if not cand:
                    continue
                nk = normalize_key(cand)
                for idx, raw_line, norm_line, seg in seg_entries:
                    if cand == raw_line or (nk and nk == norm_line):
                        matched_seg = seg
                        matched_idx = idx
                        break
                if matched_seg is not None:
                    break

        if matched_seg is not None and matched_idx is not None:
            consumed.add(matched_idx)
            if matched_idx >= cursor:
                cursor = matched_idx + 1
            sub["start"] = round(max(0.0, float(matched_seg["start_sec"]) + start_offset - lead_in), 2)
            sub["end"] = round(float(matched_seg["end_sec"]) + start_offset + tail_pad, 2)
            updated += 1

    clamped = clamp_adjacent_cues(subtitles, min_gap=min_gap)
    return updated, clamped


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--audio", type=Path, required=True, help="Narration or dialogue audio file (WAV/MP3)")
    parser.add_argument("--lines", nargs="+", required=True, help="Canonical lines in spoken order")
    parser.add_argument("--genre", type=str, default="general",
                        help="Educational genre context (e.g. stem-explainer, language-dialogue, classical-poetry)")
    parser.add_argument("--language", type=str, default="Traditional Chinese (Taiwan Mandarin) / English",
                        help="Expected spoken language/accent context for pronunciation & lexical QA")
    parser.add_argument("--model", type=str, default="gemini-2.5-flash", help="Multimodal Gemini model for audio QA")
    parser.add_argument("--update-timeline", type=Path, default=None,
                        help="Optional timeline.json to auto-align matching subtitle start/end times if QA passes")
    parser.add_argument("--lead-in", type=float, default=0.12, help="Cue lead-in padding before spoken start (default: 0.12s)")
    parser.add_argument("--tail-pad", type=float, default=0.28, help="Cue hold padding after spoken end (default: 0.28s)")
    parser.add_argument("--min-gap", type=float, default=0.06,
                        help="Minimum gap in seconds enforced when clamping adjacent cues (default: 0.06s)")
    parser.add_argument("--allow-fail-align", action="store_true",
                        help="Update timeline timestamps even when accuracy_pass is false (for diagnostics only)")
    parser.add_argument("--env-file", type=Path, default=None, help="Optional .env path")
    parser.add_argument("--out-json", type=Path, default=None, help="Optional path to save QA report JSON")
    args = parser.parse_args()

    load_dotenv_if_present(args.env_file)
    api_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    if not api_key:
        print("ERROR: GEMINI_API_KEY is not set.", file=sys.stderr)
        return 2

    audio_path = args.audio.expanduser().resolve(strict=True)
    mime_type = mimetypes.guess_type(str(audio_path))[0] or "audio/wav"
    audio_bytes = audio_path.read_bytes()

    from google import genai
    from google.genai import types

    client = genai.Client(api_key=api_key)
    numbered = "\n".join(f"{i+1}. {line}" for i, line in enumerate(args.lines))
    prompt = f"""You are a strict multilingual educational audio QA engineer (language: {args.language}; genre: {args.genre}).
Listen carefully to the attached audio file and compare what is ACTUALLY spoken against these canonical spoken lines:
{numbered}

Return ONLY valid JSON matching this exact schema:
{{
  "verbatim_transcript": "exact words/characters actually spoken across the entire file, including any mistakes or extra words",
  "accuracy_pass": true or false,
  "issues": [
    {{
      "timestamp_sec": 0.0,
      "expected": "expected word, character, or phrase",
      "heard": "what was actually pronounced or glitch heard",
      "severity": "critical" or "minor",
      "note": "concise explanation (e.g. wrong tone/word, omitted word, extra commentary, garbled audio)"
    }}
  ],
  "segments": [
    {{
      "line": "exact canonical line string copied verbatim from the numbered list above",
      "spoken_text": "what was actually heard for this line",
      "start_sec": 0.0,
      "end_sec": 0.0,
      "match": true or false
    }}
  ],
  "summary": "short overall assessment of pronunciation, pacing, speaker clarity, and accuracy"
}}

Rules:
- Be strict: if ANY word or character is omitted, duplicated, garbled, replaced with a wrong word, or includes unspoken speaker-tag leakage when not intended, set "accuracy_pass": false and list it in "issues".
- Minor natural prosody variations are acceptable; critical lexical or gross pronunciation errors fail.
- Measure "start_sec" and "end_sec" accurately in seconds (to 0.1s precision) from the actual audio waveform.
- Include one entry in "segments" for every canonical line in order."""

    last_err: Exception | None = None
    report: dict[str, Any] = {}
    for attempt in range(3):
        response = client.models.generate_content(
            model=args.model,
            contents=[
                types.Part.from_bytes(data=audio_bytes, mime_type=mime_type),
                prompt,
            ],
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                temperature=0.0 if attempt == 0 else 0.05,
            ),
        )
        try:
            report = parse_llm_json(response.text)
            last_err = None
            break
        except json.JSONDecodeError as exc:
            last_err = exc
    if last_err is not None:
        raise last_err
    if args.out_json:
        out_j = args.out_json.expanduser().resolve()
        out_j.parent.mkdir(parents=True, exist_ok=True)
        out_j.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    print(json.dumps(report, ensure_ascii=False, indent=2))

    if args.update_timeline:
        if not report.get("accuracy_pass") and not args.allow_fail_align:
            print("BLOCKED: accuracy_pass is False — refusing to auto-align timeline until speech defects are fixed.", file=sys.stderr)
            return 3
        tl_path = args.update_timeline.expanduser().resolve(strict=True)
        tl = json.loads(tl_path.read_text(encoding="utf-8"))
        narr_offset = float((tl.get("narration") or {}).get("start_offset", 0.0) or 0.0)
        updated, clamped = align_timeline_subtitles(
            tl.get("subtitles", []),
            report.get("segments", []),
            lead_in=args.lead_in,
            tail_pad=args.tail_pad,
            min_gap=args.min_gap,
            start_offset=narr_offset,
        )
        tl_path.write_text(json.dumps(tl, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"Auto-aligned {updated} subtitle cues (clamped {clamped} adjacent boundaries) in {tl_path}", file=sys.stderr)

    return 0 if report.get("accuracy_pass") else 3


if __name__ == "__main__":
    sys.exit(main())
