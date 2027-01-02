#!/usr/bin/env python3
"""
ASTRA Daily Creative Studio — Deterministic Official Logo Compositor & sRGB PNG Exporter.

Composites an untouched official brand logo onto a generated poster base image,
applies optional non-destructive edge-connected white background removal and
contoured white outline (for dark scenes without rectangular boxes), resizes/crops
cleanly to exact social dimensions, and embeds a standard sRGB ICC profile.
"""

from __future__ import annotations

import argparse
from collections import deque
from pathlib import Path

from PIL import Image, ImageCms, ImageDraw, ImageFilter


def parse_size(size_str: str) -> tuple[int, int]:
    parts = size_str.lower().split("x")
    if len(parts) != 2:
        raise ValueError(f"Invalid size '{size_str}'. Expected WxH, e.g. 1080x1080.")
    return int(parts[0]), int(parts[1])


def cover_resize(img: Image.Image, target_w: int, target_h: int) -> Image.Image:
    """Resize and center-crop image to fill (target_w, target_h) without distortion."""
    src_w, src_h = img.size
    scale = max(target_w / src_w, target_h / src_h)
    new_w = max(target_w, round(src_w * scale))
    new_h = max(target_h, round(src_h * scale))
    resized = img.resize((new_w, new_h), Image.Resampling.LANCZOS)
    left = (new_w - target_w) // 2
    top = (new_h - target_h) // 2
    return resized.crop((left, top, left + target_w, top + target_h))


def remove_edge_white_bg(logo: Image.Image, threshold: int = 238, feather: int = 18) -> Image.Image:
    """
    Edge-connected flood-fill white background removal.
    Preserves interior white lettering/shapes while knocking out outer white canvas.
    """
    rgba = logo.convert("RGBA")
    w, h = rgba.size
    px = rgba.load()

    def is_near_white(r: int, g: int, b: int, a: int) -> bool:
        if a < 10:
            return True
        return r >= threshold and g >= threshold and b >= threshold

    visited = bytearray(w * h)
    bg_mask = bytearray(w * h)
    q: deque[tuple[int, int]] = deque()

    # Seed from all 4 edges
    for x in range(w):
        for y in (0, h - 1):
            r, g, b, a = px[x, y]
            if is_near_white(r, g, b, a):
                idx = y * w + x
                if not visited[idx]:
                    visited[idx] = 1
                    bg_mask[idx] = 1
                    q.append((x, y))
    for y in range(h):
        for x in (0, w - 1):
            r, g, b, a = px[x, y]
            if is_near_white(r, g, b, a):
                idx = y * w + x
                if not visited[idx]:
                    visited[idx] = 1
                    bg_mask[idx] = 1
                    q.append((x, y))

    while q:
        cx, cy = q.popleft()
        for nx, ny in ((cx - 1, cy), (cx + 1, cy), (cx, cy - 1), (cx, cy + 1)):
            if 0 <= nx < w and 0 <= ny < h:
                nidx = ny * w + nx
                if not visited[nidx]:
                    r, g, b, a = px[nx, ny]
                    if is_near_white(r, g, b, a):
                        visited[nidx] = 1
                        bg_mask[nidx] = 1
                        q.append((nx, ny))

    # Clear background pixels & softly feather 1px fringe adjacent to background
    soft_thresh = max(0, threshold - feather)
    for y in range(h):
        row = y * w
        for x in range(w):
            idx = row + x
            if bg_mask[idx]:
                r, g, b, _ = px[x, y]
                px[x, y] = (r, g, b, 0)
            else:
                # Check if touches background for smooth anti-aliased edge
                touches_bg = (
                    (x > 0 and bg_mask[idx - 1])
                    or (x < w - 1 and bg_mask[idx + 1])
                    or (y > 0 and bg_mask[idx - w])
                    or (y < h - 1 and bg_mask[idx + w])
                )
                if touches_bg:
                    r, g, b, a = px[x, y]
                    lum = min(r, g, b)
                    if lum > soft_thresh and feather > 0:
                        factor = max(0.0, min(1.0, (threshold - lum) / float(feather)))
                        px[x, y] = (r, g, b, int(a * factor))

    # Trim transparent margins cleanly
    bbox = rgba.getbbox()
    return rgba.crop(bbox) if bbox else rgba


def add_white_contour(logo: Image.Image, radius: int) -> Image.Image:
    """Apply a crisp contoured white halo around non-transparent logo pixels."""
    if radius <= 0:
        return logo
    pad = radius + 4
    w, h = logo.size
    canvas = Image.new("RGBA", (w + pad * 2, h + pad * 2), (0, 0, 0, 0))
    canvas.paste(logo, (pad, pad), logo)

    alpha = canvas.getchannel("A")
    # Dilate alpha using MaxFilter iteratively for smooth circular contour
    dilated = alpha
    steps = max(1, radius)
    for _ in range(steps):
        dilated = dilated.filter(ImageFilter.MaxFilter(3))
    dilated = dilated.filter(ImageFilter.GaussianBlur(radius=0.8))
    # Strengthen contour opacity while keeping smooth edges
    dilated = dilated.point(lambda p: min(255, int(p * 1.35)))

    outline = Image.new("RGBA", canvas.size, (255, 255, 255, 0))
    outline.putalpha(dilated)
    combined = Image.alpha_composite(outline, canvas)
    bbox = combined.getbbox()
    return combined.crop(bbox) if bbox else combined


def add_badge_backdrop(logo: Image.Image, padding: int = 16, radius: int = 16) -> Image.Image:
    """Place logo inside a clean translucent white rounded badge."""
    w, h = logo.size
    bw, bh = w + padding * 2, h + padding * 2
    badge = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
    draw = ImageDraw.Draw(badge)
    draw.rounded_rectangle([(0, 0), (bw - 1, bh - 1)], radius=radius, fill=(255, 255, 255, 238))
    badge.alpha_composite(logo, (padding, padding))
    return badge


def compute_position(
    poster_w: int, poster_h: int, logo_w: int, logo_h: int, position: str, margin: int
) -> tuple[int, int]:
    pos = position.lower()
    if pos == "top-right":
        return poster_w - logo_w - margin, margin
    if pos == "top-left":
        return margin, margin
    if pos == "top-center":
        return (poster_w - logo_w) // 2, margin
    if pos == "bottom-right":
        return poster_w - logo_w - margin, poster_h - logo_h - margin
    if pos == "bottom-left":
        return margin, poster_h - logo_h - margin
    if pos == "bottom-center":
        return (poster_w - logo_w) // 2, poster_h - logo_h - margin
    raise ValueError(f"Unsupported position: {position}")


def main() -> None:
    parser = argparse.ArgumentParser(description="ASTRA deterministic logo compositor & sRGB PNG exporter.")
    parser.add_argument("--base", required=True, help="Path to base generated poster image")
    parser.add_argument("--logo", required=True, help="Path to untouched official brand logo")
    parser.add_argument("--out", required=True, help="Output PNG path")
    parser.add_argument("--size", default="1080x1080", help="Target WxH (default: 1080x1080)")
    parser.add_argument(
        "--position",
        default="top-right",
        choices=["top-right", "top-left", "top-center", "bottom-right", "bottom-left", "bottom-center"],
        help="Logo anchor corner (default: top-right)",
    )
    parser.add_argument("--scale", type=float, default=0.24, help="Logo width fraction of poster width (default: 0.24)")
    parser.add_argument("--margin", type=int, default=38, help="Edge margin in px (default: 38)")
    parser.add_argument("--remove-white-bg", action="store_true", help="Remove edge-connected white logo background")
    parser.add_argument("--white-threshold", type=int, default=238, help="White removal threshold 0-255 (default: 238)")
    parser.add_argument("--white-contour", type=int, default=0, help="Contoured white outline radius in px (default: 0)")
    parser.add_argument("--badge-bg", action="store_true", help="Place logo on a clean rounded white badge")
    args = parser.parse_args()

    target_w, target_h = parse_size(args.size)

    base = Image.open(args.base).convert("RGBA")
    poster = cover_resize(base, target_w, target_h)

    logo = Image.open(args.logo).convert("RGBA")
    if args.remove_white_bg:
        logo = remove_edge_white_bg(logo, threshold=args.white_threshold)
    else:
        bbox = logo.getbbox()
        if bbox:
            logo = logo.crop(bbox)

    # Scale logo proportionally based on target poster width
    max_logo_w = max(32, round(target_w * args.scale))
    max_logo_h = max(32, round(target_h * 0.24))
    lw, lh = logo.size
    ratio = min(max_logo_w / lw, max_logo_h / lh)
    logo = logo.resize((max(1, round(lw * ratio)), max(1, round(lh * ratio))), Image.Resampling.LANCZOS)

    if args.white_contour > 0:
        logo = add_white_contour(logo, args.white_contour)
    if args.badge_bg:
        logo = add_badge_backdrop(logo)

    x, y = compute_position(target_w, target_h, logo.width, logo.height, args.position, args.margin)
    poster.alpha_composite(logo, (x, y))

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    srgb_profile = ImageCms.ImageCmsProfile(ImageCms.createProfile("sRGB")).tobytes()
    final_rgb = poster.convert("RGB")
    final_rgb.save(out_path, format="PNG", icc_profile=srgb_profile, optimize=True)
    print(f"OK: {out_path} ({final_rgb.size[0]}x{final_rgb.size[1]} PNG, sRGB ICC embedded)")


if __name__ == "__main__":
    main()
