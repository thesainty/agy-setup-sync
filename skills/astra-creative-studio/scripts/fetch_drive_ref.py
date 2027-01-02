#!/usr/bin/env python3
"""
ASTRA Daily Creative Studio — On-Demand Google Drive Reference Fetcher.

Lists or downloads any of the 138 indexed reference files from Yeto's Google Drive
ASTRA Reference Images folder (including the 34 large >5 MB lossless PNGs kept
out of Git to keep repository clones fast).
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path


def load_index(studio_dir: Path) -> dict:
    idx_path = studio_dir / "DRIVE-REFERENCE-INDEX.json"
    if not idx_path.exists():
        raise FileNotFoundError(f"Missing {idx_path}")
    return json.loads(idx_path.read_text(encoding="utf-8"))


def main() -> None:
    parser = argparse.ArgumentParser(description="Fetch on-demand ASTRA reference images from Google Drive.")
    parser.add_argument("--studio", default="/home/antigravity/thesainty/astra-creative-studio", help="Studio root path")
    parser.add_argument("--brand", help="Filter by brand (HESREAL, APLUS, ROCKMASTER, PUMPNGO, SPACEDEPOT, LOGOS)")
    parser.add_argument("--list", action="store_true", help="List indexed Drive files")
    parser.add_argument("--missing-only", action="store_true", help="Only list/fetch files not already synced in Git")
    parser.add_argument("--match", help="Substring match on filename/path to download")
    parser.add_argument("--out-dir", help="Optional output directory (defaults to /tmp/astra-drive-refs)")
    args = parser.parse_args()

    studio_dir = Path(args.studio)
    index = load_index(studio_dir)
    files = index["files"]

    if args.brand:
        files = [f for f in files if f["brand"].upper() == args.brand.upper()]
    if args.missing_only:
        files = [f for f in files if not f.get("in_git")]
    if args.match:
        needle = args.match.lower()
        files = [f for f in files if needle in f["local_path"].lower() or needle in f["drive_path"].lower()]

    if args.list or not args.match:
        for f in files:
            status = "IN_GIT" if f.get("in_git") else "DRIVE_ONLY"
            mb = f["size_bytes"] / (1024 * 1024)
            print(f"[{status:10s}] {f['brand']:10s} {mb:5.2f} MB  {f['local_path']}  (id={f['drive_id']})")
        print(f"\nMatched {len(files)} file(s). Pass --match <name> to download on demand.")
        return

    out_root = Path(args.out_dir) if args.out_dir else Path("/tmp/astra-drive-refs")
    out_root.mkdir(parents=True, exist_ok=True)
    for f in files:
        local_git = studio_dir / f["local_path"]
        if local_git.exists():
            print(f"LOCAL: {local_git}")
            continue
        dest = out_root / Path(f["local_path"]).name
        proc = subprocess.run(
            ["gdrive", "readonly", "download", f["drive_id"], "--out", str(dest)],
            capture_output=True,
            text=True,
        )
        if proc.returncode != 0:
            print(f"ERROR downloading {f['local_path']}: {proc.stderr.strip()}", file=sys.stderr)
            sys.exit(1)
        print(f"DOWNLOADED: {dest}")


if __name__ == "__main__":
    main()
