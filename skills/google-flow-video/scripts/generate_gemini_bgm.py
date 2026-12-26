#!/usr/bin/env python3
"""Generate instrumental BGM via Google AI Studio / Gemini Lyria API.

Aligns with official google-genai Interactions API:
- lyria-3-clip-preview (30-second clip, ideal for short films; loopable in assemble_video.py)
- lyria-3.5 (full-length track)
Supports optional reference image (Image-to-Music) to match visual mood and reports duration_sec.
"""
from __future__ import annotations

import argparse
import base64
import json
import mimetypes
import os
import shutil
import subprocess
import sys
from pathlib import Path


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


def probe_duration_sec(path: Path) -> float | None:
    ffprobe = shutil.which("ffprobe")
    if not ffprobe:
        return None
    proc = subprocess.run(
        [ffprobe, "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(path)],
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode == 0 and proc.stdout.strip():
        try:
            return round(float(proc.stdout.strip()), 3)
        except ValueError:
            return None
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prompt", type=str, required=True, help="Music style, instruments, tempo, and mood prompt")
    parser.add_argument("--image", type=Path, default=None, help="Optional reference still for Image-to-Music mood guidance")
    parser.add_argument("--model", type=str, default="lyria-3-clip-preview",
                        help="Lyria model (lyria-3-clip-preview for ~30s clips, lyria-3.5 for full tracks)")
    parser.add_argument("--env-file", type=Path, default=None, help="Optional .env file containing GEMINI_API_KEY")
    parser.add_argument("--output", "-o", type=Path, default=Path("bgm.mp3"), help="Output MP3 path")
    args = parser.parse_args()

    load_dotenv_if_present(args.env_file)
    api_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    if not api_key:
        print(
            "ERROR: GEMINI_API_KEY is not set. Get a key at https://aistudio.google.com/apikey "
            "and export GEMINI_API_KEY=... or place it in ~/.config/google-flow/.env.",
            file=sys.stderr,
        )
        return 2

    from google import genai

    client = genai.Client(api_key=api_key, http_options={"api_version": "v1beta"})

    if args.image:
        img_path = args.image.expanduser().resolve(strict=True)
        mime_type = mimetypes.guess_type(str(img_path))[0] or "image/jpeg"
        b64 = base64.b64encode(img_path.read_bytes()).decode("utf-8")
        inp = [
            {"type": "text", "text": args.prompt},
            {"type": "image", "data": b64, "mime_type": mime_type},
        ]
    else:
        inp = args.prompt

    interaction = client.interactions.create(model=args.model, input=inp)

    audio_b64 = None
    if getattr(interaction, "output_audio", None) and getattr(interaction.output_audio, "data", None):
        audio_b64 = interaction.output_audio.data
    else:
        for step in getattr(interaction, "steps", []) or []:
            if getattr(step, "type", "") == "model_output":
                for item in getattr(step, "content", []) or []:
                    if getattr(item, "type", "") == "audio" and getattr(item, "data", None):
                        audio_b64 = item.data
                        break

    if not audio_b64:
        raise RuntimeError(f"Lyria model {args.model} did not return audio data")

    out_path = args.output.expanduser().resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    raw = audio_b64 if isinstance(audio_b64, bytes) else base64.b64decode(audio_b64)
    out_path.write_bytes(raw)
    duration_sec = probe_duration_sec(out_path)

    print(
        json.dumps(
            {
                "status": "ok",
                "output": str(out_path),
                "model": args.model,
                "bytes": out_path.stat().st_size,
                "duration_sec": duration_sec,
                "watermark": "SynthID",
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
