#!/usr/bin/env python3
"""Report local media facts without inventing a creative quality score."""
import argparse
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path


def inspect(path: Path, decode: bool) -> dict:
    path = path.expanduser().resolve(strict=True)
    if not path.is_file() or not path.stat().st_size:
        raise ValueError("Input must be a nonempty regular file")
    ffprobe = shutil.which("ffprobe")
    if not ffprobe:
        raise RuntimeError("ffprobe is required; install it using an authorized package source")
    process = subprocess.run(
        [ffprobe, "-v", "error", "-show_format", "-show_streams", "-of", "json", str(path)],
        capture_output=True, text=True, timeout=60, check=True,
    )
    probe = json.loads(process.stdout)
    streams = probe.get("streams", [])
    if not any(s.get("codec_type") in ("video", "audio") for s in streams):
        raise ValueError("No audio or video stream found")
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)
    keys = ("index", "codec_type", "codec_name", "width", "height", "pix_fmt",
            "avg_frame_rate", "r_frame_rate", "duration", "nb_frames",
            "sample_rate", "channels", "channel_layout")
    result = {
        "file": str(path), "bytes": path.stat().st_size,
        "sha256": digest.hexdigest(), "format": probe.get("format", {}).get("format_name"),
        "duration_seconds": probe.get("format", {}).get("duration"),
        "streams": [{key: stream[key] for key in keys if key in stream} for stream in streams],
        "decode": "not_run", "visual_review": "not_performed_by_this_script",
        "audio_review": "not_performed_by_this_script",
    }
    if decode:
        ffmpeg = shutil.which("ffmpeg")
        if not ffmpeg:
            raise RuntimeError("ffmpeg is required for --decode")
        subprocess.run(
            [ffmpeg, "-v", "error", "-xerror", "-i", str(path), "-map", "0:v?",
             "-map", "0:a?", "-f", "null", "-"],
            capture_output=True, text=True, timeout=120, check=True,
        )
        result["decode"] = "passed"
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--decode", action="store_true", help="Decode all video/audio streams")
    args = parser.parse_args()
    try:
        result = inspect(args.file, args.decode)
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        detail = error.stderr.strip() if isinstance(error, subprocess.CalledProcessError) else str(error)
        print(json.dumps({"status": "error", "detail": detail}, ensure_ascii=False), file=sys.stderr)
        return 1
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
