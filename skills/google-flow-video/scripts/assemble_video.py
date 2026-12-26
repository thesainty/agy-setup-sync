#!/usr/bin/env python3
"""Deterministic FFmpeg video assembly for Google Flow educational & narrative films.

Features (v1.0 — P0 + P1 + P2 complete):
- Anti-jitter Lanczos normalization for 16:9 (1920x1080), 9:16 (1080x1920), or custom dimensions
- Video clips, shimmer-free oversampled still-image motion cards, and generated Title/Step Cards
- Curated xfade transition allowlist (cut, xfade/fade, fadeblack, fadewhite, dissolve, smoothleft, wipeleft)
- Frame-accurate J-cut / L-cut audio split-edits (`audio_offset` negative=J-cut, positive=L-cut)
- Verified Traditional Chinese font discovery (`Noto Serif TC` Bold default) + vertical CJK punctuation
- Token-aware mixed CJK/English auto-wrapping, bilingual stacked subtitles, speaker/step badges
- Readability backdrops (`shadow`, `stroke`, `pill`, `scrim`), 9:16 mobile UI safe zones, adjacent-cue clamping
- Sidecar `.srt` and `.vtt` subtitle export
- Seamless crossfaded BGM looping, 3-track sidechain ducking, and EBU R128 loudness normalization (`loudnorm`)
"""
from __future__ import annotations

import argparse
import json
import math
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any


DEFAULT_FONT_PREFERENCES = [
    "Noto Serif TC",
    "Noto Serif CJK TC",
    "PingFang TC",
    "Songti TC",
    "STSong",
    "Apple LiSung",
    "BiauKaiTC",
    "Heiti TC",
]

ALLOWED_TRANSITIONS = {
    "cut",
    "xfade",
    "fade",
    "fadeblack",
    "fadewhite",
    "dissolve",
    "smoothleft",
    "wipeleft",
}

STILL_MOTION_ALIASES = {
    "none": "none",
    "static": "none",
    "gentle_push": "gentle_push",
    "push_in": "gentle_push",
    "gentle_pull": "gentle_pull",
    "pull_out": "gentle_pull",
    "pan_right": "pan_right",
    "pan": "pan_right",
    "pan_left": "pan_left",
}
ALLOWED_STILL_MOTIONS = set(STILL_MOTION_ALIASES.keys())
IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp", ".bmp"}

VERTICAL_PUNCT_MAP = {
    "（": "︵",
    "）": "︶",
    "(": "︵",
    ")": "︶",
    "「": "﹁",
    "」": "﹂",
    "『": "﹃",
    "』": "﹄",
    "《": "︽",
    "》": "︾",
    "〈": "︿",
    "〉": "﹀",
    "【": "︻",
    "】": "︼",
    "〔": "︹",
    "〕": "︺",
    "—": "︱",
    "─": "︱",
    "–": "︲",
    "ー": "︱",
    "…": "︙",
    "⋯": "︙",
    "～": "︱",
    "~": "︱",
    "，": "︐",
    "、": "︑",
    "。": "︒",
    "；": "︔",
    "：": "︓",
    "！": "︕",
    "？": "︖",
}

CLOSING_CJK_PUNCT = set("，。、！？；：）》」』】〉〕,.!?;:)]}")


def _parse_rate(rate_str: str | None) -> float:
    if not rate_str or rate_str in ("0/0", "0"):
        return 0.0
    if "/" in rate_str:
        num, den = rate_str.split("/", 1)
        d = float(den)
        return float(num) / d if d != 0.0 else 0.0
    return float(rate_str)


def probe_media(path: Path) -> dict[str, Any]:
    ffprobe = shutil.which("ffprobe")
    if not ffprobe:
        raise RuntimeError("ffprobe is required")
    proc = subprocess.run(
        [ffprobe, "-v", "error", "-show_format", "-show_streams", "-of", "json", str(path)],
        capture_output=True,
        text=True,
        timeout=60,
        check=True,
    )
    data = json.loads(proc.stdout)
    streams = data.get("streams", [])
    has_audio = any(s.get("codec_type") == "audio" for s in streams)
    fmt_duration = float(data.get("format", {}).get("duration", 0.0) or 0.0)
    video_duration = fmt_duration
    for s in streams:
        if s.get("codec_type") == "video":
            if s.get("duration") not in (None, "", "N/A"):
                video_duration = float(s["duration"])
            elif s.get("nb_frames") not in (None, "", "N/A"):
                fps_val = _parse_rate(s.get("avg_frame_rate") or s.get("r_frame_rate"))
                if fps_val > 0.0:
                    video_duration = float(s["nb_frames"]) / fps_val
            break
    return {
        "has_audio": has_audio,
        "duration": fmt_duration,
        "video_duration": video_duration if video_duration > 0.0 else fmt_duration,
    }


def font_covers_text(font: Any, sample_text: str) -> bool:
    for ch in sample_text:
        if ch.isspace():
            continue
        mask = font.getmask(ch)
        if mask.size[0] == 0 or mask.size[1] == 0:
            return False
    return True


def discover_font(
    explicit_path: str | None,
    preferences: list[str],
    required_text: str = "春眠不覺曉處處聞啼鳥電寫維動畫",
) -> tuple[Path, int]:
    from PIL import ImageFont

    # Filter out control chars so glyph checks inspect printable characters only
    clean_req = "".join(ch for ch in required_text if ch.isprintable() and not ch.isspace())
    if not clean_req:
        clean_req = "春眠不覺曉處處聞啼鳥"

    def find_covering_face(path: Path) -> int | None:
        max_idx = 12 if path.suffix.lower() in (".ttc", ".otc") else 1
        preferred_hit: int | None = None
        fallback_hit: int | None = None
        for idx in range(max_idx):
            try:
                f = ImageFont.truetype(str(path), 48, index=idx)
            except OSError:
                break
            if not font_covers_text(f, clean_req):
                continue
            family = " ".join(f.getname()).lower()
            if any(tag in family for tag in ("tc", "traditional", "tw", "hk", "sung", "kai")):
                return idx
            if fallback_hit is None:
                fallback_hit = idx
        return preferred_hit if preferred_hit is not None else fallback_hit

    if explicit_path:
        p = Path(explicit_path).expanduser().resolve()
        if p.is_file():
            face_idx = find_covering_face(p)
            if face_idx is not None:
                return p, face_idx
            raise RuntimeError(f"Configured font_path does not cover required glyphs: {explicit_path}")
        raise FileNotFoundError(f"Configured font_path not found: {explicit_path}")

    fc_list = shutil.which("fc-list")
    candidates: list[Path] = []
    if fc_list:
        for family in preferences:
            proc = subprocess.run(
                [fc_list, f":family={family}:lang=zh-tw", "file"],
                capture_output=True,
                text=True,
                timeout=15,
            )
            for line in proc.stdout.splitlines():
                raw = line.split(":", 1)[0].strip()
                if raw and Path(raw).is_file() and Path(raw) not in candidates:
                    candidates.append(Path(raw))
        if not candidates:
            proc = subprocess.run(
                [fc_list, ":lang=zh-tw", "file"],
                capture_output=True,
                text=True,
                timeout=15,
            )
            for line in proc.stdout.splitlines():
                raw = line.split(":", 1)[0].strip()
                if raw and Path(raw).is_file() and Path(raw) not in candidates:
                    candidates.append(Path(raw))

    platform_fallbacks = [
        # macOS
        Path.home() / "Library/Fonts/NotoSerifTC-VariableFont_wght.ttf",
        Path("/Library/Fonts/NotoSerifTC-VariableFont_wght.ttf"),
        Path("/System/Library/Fonts/PingFang.ttc"),
        Path("/System/Library/Fonts/Supplemental/Songti.ttc"),
        Path("/System/Library/Fonts/STHeiti Medium.ttc"),
        Path("/Library/Fonts/Arial Unicode.ttf"),
        # Linux
        Path.home() / ".local/share/fonts/NotoSerifTC-VariableFont_wght.ttf",
        Path.home() / ".fonts/NotoSerifTC-VariableFont_wght.ttf",
        Path("/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"),
        Path("/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc"),
        Path("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"),
        Path("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"),
        Path("/usr/share/fonts/noto-cjk/NotoSerifCJK-Bold.ttc"),
        Path("/usr/share/fonts/noto-cjk/NotoSansCJK-Regular.ttc"),
        Path("/usr/share/fonts/truetype/noto/NotoSerifTC-VariableFont_wght.ttf"),
        Path("/usr/share/fonts/truetype/arphic/uming.ttc"),
        Path("/usr/share/fonts/truetype/arphic/ukai.ttc"),
        # Windows
        Path("C:/Windows/Fonts/NotoSerifTC-VariableFont_wght.ttf"),
        Path("C:/Windows/Fonts/msjhbd.ttc"),
        Path("C:/Windows/Fonts/msjh.ttc"),
        Path("C:/Windows/Fonts/kaiu.ttf"),
        Path("C:/Windows/Fonts/mingliu.ttc"),
    ]
    for p in platform_fallbacks:
        if p.is_file() and p not in candidates:
            candidates.append(p)

    for path in candidates:
        face_idx = find_covering_face(path)
        if face_idx is not None:
            return path, face_idx

    raise RuntimeError("No usable Chinese TrueType/OpenType font covering all glyphs found; set font_path in timeline.json")


def apply_font_weight(font: Any, weight: str | int | None) -> None:
    if not weight:
        return
    try:
        if isinstance(weight, int):
            font.set_variation_by_axes([weight])
            return
        w_str = str(weight).strip()
        try:
            font.set_variation_by_name(w_str)
            return
        except (OSError, ValueError, AttributeError):
            pass
        weight_map = {
            "extralight": 200,
            "light": 300,
            "regular": 400,
            "medium": 500,
            "semibold": 600,
            "bold": 700,
            "extrabold": 800,
            "black": 900,
        }
        axis_val = weight_map.get(w_str.lower())
        if axis_val is not None:
            font.set_variation_by_axes([axis_val])
    except (OSError, ValueError, AttributeError):
        pass


def tokenize_for_wrap(text: str) -> list[str]:
    """Split mixed CJK and Latin text into wrappable tokens without breaking English words."""
    tokens: list[str] = []
    for m in re.finditer(r"[A-Za-z0-9_'-]+(?:\s+)?|\s+|.", text):
        tokens.append(m.group(0))
    return tokens


def wrap_text_lines(draw: Any, text: str, font: Any, max_width: int) -> list[str]:
    lines: list[str] = []
    for raw_para in text.splitlines():
        para = raw_para.strip()
        if not para:
            continue
        tokens = tokenize_for_wrap(para)
        para_lines: list[str] = []
        cur = ""
        for tok in tokens:
            cand = cur + tok
            bbox = draw.textbbox((0, 0), cand.rstrip(), font=font)
            w = bbox[2] - bbox[0]
            if cur and w > max_width:
                stripped_tok = tok.strip()
                if stripped_tok in CLOSING_CJK_PUNCT and len(stripped_tok) == 1:
                    cur += stripped_tok
                    para_lines.append(cur.strip())
                    cur = ""
                else:
                    para_lines.append(cur.strip())
                    cur = tok.lstrip()
            else:
                cur = cand
        if cur.strip():
            para_lines.append(cur.strip())

        # Rebalance 2-line wraps when greedy wrapping leaves a short orphan tail line
        if len(para_lines) == 2 and len(tokens) >= 4:
            b0 = draw.textbbox((0, 0), para_lines[0], font=font)
            b1 = draw.textbbox((0, 0), para_lines[1], font=font)
            w0, w1 = b0[2] - b0[0], b1[2] - b1[0]
            if w0 > 0 and w1 < w0 * 0.55:
                best_pair: list[str] | None = None
                best_diff = abs(w0 - w1)
                for k in range(1, len(tokens)):
                    left = "".join(tokens[:k]).strip()
                    right = "".join(tokens[k:]).strip()
                    if not left or not right or right[0] in CLOSING_CJK_PUNCT:
                        continue
                    lb = draw.textbbox((0, 0), left, font=font)
                    rb = draw.textbbox((0, 0), right, font=font)
                    lw, rw = lb[2] - lb[0], rb[2] - rb[0]
                    if lw <= max_width and rw <= max_width:
                        diff = abs(lw - rw)
                        if diff < best_diff:
                            best_diff = diff
                            best_pair = [left, right]
                if best_pair is not None:
                    para_lines = best_pair

        lines.extend(para_lines)
    return lines or [text]


def map_vertical_char(ch: str, font: Any) -> tuple[str, bool]:
    """Return (mapped_char, needs_corner_punct_offset)."""
    if ch in VERTICAL_PUNCT_MAP:
        v_ch = VERTICAL_PUNCT_MAP[ch]
        if font_covers_text(font, v_ch):
            return v_ch, False
        if ch in "，、。":
            return ch, True
    return ch, False


def compute_safe_zone(width: int, height: int, safe_zone_preset: str | None) -> dict[str, int]:
    is_portrait = (safe_zone_preset == "vertical_9_16") or (safe_zone_preset is None and height > width)
    if is_portrait:
        return {
            "is_portrait": 1,
            "left": int(width * 0.07),
            "right": int(width * 0.14),   # Avoid right-side social action icons
            "top": int(height * 0.12),    # Avoid top status bar
            "bottom": int(height * 0.22), # Avoid bottom platform caption/scrub chrome
        }
    return {
        "is_portrait": 0,
        "left": int(width * 0.075),
        "right": int(width * 0.075),
        "top": int(height * 0.10),
        "bottom": int(height * 0.095),
    }


def draw_text_with_style(
    draw: Any,
    xy: tuple[int, int],
    text: str,
    font: Any,
    fill: tuple[int, int, int, int],
    shadow_color: tuple[int, int, int, int],
    backdrop: str,
    stroke_width: int,
    stroke_color: tuple[int, int, int, int],
) -> None:
    x, y = xy
    if backdrop in ("stroke", "pill", "scrim") and stroke_width > 0:
        for dx, dy in ((-2, 2), (0, 3)):
            draw.text((x + dx, y + dy), text, font=font, fill=shadow_color)
        draw.text(
            (x, y),
            text,
            font=font,
            fill=fill,
            stroke_width=stroke_width,
            stroke_fill=stroke_color,
        )
    else:
        for dx, dy in ((-2, 2), (2, 2), (0, 3), (-1, -1)):
            draw.text((x + dx, y + dy), text, font=font, fill=shadow_color)
        draw.text((x, y), text, font=font, fill=fill)


def render_title_card_png(
    clip: dict[str, Any],
    base_dir: Path,
    width: int,
    height: int,
    font_path: Path,
    font_index: int,
    out_path: Path,
    default_weight: str | int | None = "Bold",
) -> None:
    from PIL import Image, ImageDraw, ImageFont

    bg_color = tuple(clip.get("bg_color", [16, 22, 29]))
    if clip.get("bg_image"):
        bg_img_path = (base_dir / clip["bg_image"]).resolve(strict=True)
        raw_bg = Image.open(bg_img_path).convert("RGB")
        cbr = float(clip.get("crop_bottom_ratio", 0.0))
        if cbr > 1e-4:
            keep = 1.0 - cbr
            cw = max(2, int(raw_bg.width * keep))
            ch = max(2, int(raw_bg.height * keep))
            cx0 = (raw_bg.width - cw) // 2
            raw_bg = raw_bg.crop((cx0, 0, cx0 + cw, ch))
        scale = max(width / raw_bg.width, height / raw_bg.height)
        nw, nh = int(raw_bg.width * scale), int(raw_bg.height * scale)
        resized = raw_bg.resize((nw, nh), Image.Resampling.LANCZOS)
        left = (nw - width) // 2
        top = (nh - height) // 2
        img = resized.crop((left, top, left + width, top + height)).convert("RGBA")
        dim_alpha = int(float(clip.get("bg_dim", 0.62)) * 255)
        overlay = Image.new("RGBA", (width, height), (10, 14, 20, dim_alpha))
        img = Image.alpha_composite(img, overlay)
    else:
        img = Image.new("RGBA", (width, height), (*bg_color[:3], 255))

    ui_layer = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(ui_layer)
    is_portrait = height > width
    safe_w = int(width * (0.78 if is_portrait else 0.76))

    title_text = str(clip.get("title", "")).strip()
    subtitle_text = str(clip.get("subtitle", "")).strip()
    kicker_text = str(clip.get("kicker", "")).strip()
    accent = tuple(clip.get("accent_color", [218, 179, 108, 255]))
    title_color = tuple(clip.get("color", [248, 246, 238, 255]))
    sub_color = tuple(clip.get("subtitle_color", [205, 214, 224, 245]))

    title_size = int(clip.get("title_font_size", 64 if is_portrait else 74))
    sub_size = int(clip.get("subtitle_font_size", 36 if is_portrait else 40))
    kicker_size = int(clip.get("kicker_font_size", 28 if is_portrait else 30))

    title_font = ImageFont.truetype(str(font_path), title_size, index=font_index)
    apply_font_weight(title_font, clip.get("font_weight", default_weight))
    sub_font = ImageFont.truetype(str(font_path), sub_size, index=font_index)
    apply_font_weight(sub_font, "Medium")
    kicker_font = ImageFont.truetype(str(font_path), kicker_size, index=font_index)
    apply_font_weight(kicker_font, "Bold")

    title_lines = wrap_text_lines(draw, title_text, title_font, safe_w) if title_text else []
    sub_lines = wrap_text_lines(draw, subtitle_text, sub_font, safe_w) if subtitle_text else []

    line_gap_t = int(title_size * 0.30)
    line_gap_s = int(sub_size * 0.28)
    total_h = 0
    if kicker_text:
        total_h += kicker_size + 36
    total_h += len(title_lines) * title_size + max(0, len(title_lines) - 1) * line_gap_t
    if sub_lines:
        total_h += 34 + len(sub_lines) * sub_size + max(0, len(sub_lines) - 1) * line_gap_s

    center_y = int(height * (0.43 if is_portrait else 0.48))
    cur_y = center_y - total_h // 2

    if kicker_text:
        kb = draw.textbbox((0, 0), kicker_text, font=kicker_font)
        kw, kh = kb[2] - kb[0], kb[3] - kb[1]
        px = (width - kw) // 2
        pad_x, pad_y = 22, 10
        draw.rounded_rectangle(
            (px - pad_x, cur_y - pad_y, px + kw + pad_x, cur_y + kh + pad_y),
            radius=12,
            fill=(accent[0], accent[1], accent[2], 38),
            outline=(accent[0], accent[1], accent[2], 190),
            width=2,
        )
        draw.text((px - kb[0], cur_y - kb[1]), kicker_text, font=kicker_font, fill=accent)
        cur_y += kh + 42

    for line in title_lines:
        tb = draw.textbbox((0, 0), line, font=title_font)
        tw, th = tb[2] - tb[0], tb[3] - tb[1]
        tx = (width - tw) // 2 - tb[0]
        draw_text_with_style(
            draw,
            (tx, cur_y - tb[1]),
            line,
            title_font,
            title_color,
            (8, 10, 14, 210),
            "stroke",
            2,
            (10, 12, 16, 220),
        )
        cur_y += max(th, title_size) + line_gap_t

    if sub_lines:
        bar_w = min(140, width // 6)
        draw.rounded_rectangle(
            ((width - bar_w) // 2, cur_y + 4, (width + bar_w) // 2, cur_y + 8),
            radius=2,
            fill=accent,
        )
        cur_y += 28
        for line in sub_lines:
            sb = draw.textbbox((0, 0), line, font=sub_font)
            sw, sh = sb[2] - sb[0], sb[3] - sb[1]
            sx = (width - sw) // 2 - sb[0]
            draw.text((sx, cur_y - sb[1]), line, font=sub_font, fill=sub_color)
            cur_y += max(sh, sub_size) + line_gap_s

    img = Image.alpha_composite(img, ui_layer)
    img.convert("RGB").save(out_path, format="PNG")


def render_subtitle_png(
    sub: dict[str, Any],
    width: int,
    height: int,
    font_path: Path,
    font_index: int,
    out_path: Path,
    default_weight: str | int | None = "Bold",
    default_backdrop: str | None = None,
    safe_zone_preset: str | None = None,
) -> tuple[int, int, int, int] | None:
    from PIL import Image, ImageDraw, ImageFont

    text = str(sub.get("text", "")).strip()
    if not text:
        raise ValueError("Subtitle text must be non-empty")

    secondary_text = str(sub.get("secondary_text", "") or sub.get("translation", "")).strip()
    speaker = str(sub.get("speaker", "")).strip()
    mode = str(sub.get("mode", "horizontal"))
    align = str(sub.get("align", "left" if mode == "vertical" else "center"))
    safe = compute_safe_zone(width, height, safe_zone_preset)
    is_portrait = bool(safe["is_portrait"])

    default_fs = 56 if mode == "vertical" else (46 if is_portrait else 44)
    font_size = int(sub.get("font_size", default_fs))
    sec_font_size = int(sub.get("secondary_font_size", max(24, round(font_size * 0.74))))
    spk_font_size = int(sub.get("speaker_font_size", max(22, round(font_size * 0.66))))

    font_weight = sub.get("font_weight", default_weight)
    color = tuple(sub.get("color", [248, 246, 238, 255]))
    sec_color = tuple(sub.get("secondary_color", [214, 228, 245, 248]))
    accent_color = tuple(sub.get("accent_color", [232, 190, 112, 255]))
    shadow_color = tuple(sub.get("shadow_color", [10, 14, 18, 220]))
    stroke_color = tuple(sub.get("stroke_color", [10, 14, 18, 235]))
    backdrop = str(sub.get("backdrop", default_backdrop or ("stroke" if mode == "vertical" else "pill"))).lower()
    stroke_width = int(sub.get("stroke_width", 2 if backdrop in ("stroke", "scrim") else (1 if backdrop == "pill" else 0)))

    img = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    font = ImageFont.truetype(str(font_path), font_size, index=font_index)
    apply_font_weight(font, font_weight)
    sec_font = ImageFont.truetype(str(font_path), sec_font_size, index=font_index)
    apply_font_weight(sec_font, "Medium")
    spk_font = ImageFont.truetype(str(font_path), spk_font_size, index=font_index)
    apply_font_weight(spk_font, "Bold")

    content_bbox: tuple[int, int, int, int] | None = None

    if mode == "vertical":
        column_index = int(sub.get("column_index", 0))
        margin_x = int(sub.get("margin_x", safe["left"]))
        margin_y = int(sub.get("margin_y", max(safe["top"], int(height * 0.14))))
        max_col_h = height - margin_y - max(safe["bottom"], int(height * 0.10))
        ref_fs = max(
            font_size,
            int(sub.get("reference_font_size", sub.get("_group_ref_font_size", font_size))),
        )
        col_step = int(sub.get("column_step", round(ref_fs * 1.56)))
        char_step = int(font_size * 1.16)
        max_chars_per_col = max(2, max_col_h // max(1, char_step))

        # Auto-wrap overly tall vertical text into consecutive right-to-left sub-columns
        wrapped_cols = [text[i : i + max_chars_per_col] for i in range(0, len(text), max_chars_per_col)]
        total_cols = int(sub.get("total_columns", max(column_index + len(wrapped_cols), 2)))

        if backdrop == "scrim":
            scrim_w = min(width // 2, max(margin_x, safe["left"]) + (total_cols + 1) * col_step)
            for sx in range(scrim_w):
                ratio = 1.0 - (sx / float(max(1, scrim_w)))
                alpha = int(125 * (ratio ** 1.5))
                lx = (width - 1 - sx) if align == "right" else sx
                draw.line([(lx, 0), (lx, height)], fill=(10, 14, 18, alpha))

        min_x, min_y, max_x, max_y = width, height, 0, 0
        for sub_col_offset, col_chars in enumerate(wrapped_cols):
            eff_col = column_index + sub_col_offset
            if align == "right":
                col_zero_center = width - max(margin_x, safe["right"]) - ref_fs // 2
                col_center = col_zero_center - eff_col * col_step
                x = col_center - font_size // 2
            else:
                eff_left = max(margin_x, safe["left"])
                zone_right_center = eff_left + (total_cols - 1) * col_step + ref_fs // 2
                col_center = zone_right_center - eff_col * col_step
                x = col_center - font_size // 2

            if backdrop == "pill":
                col_h = len(col_chars) * char_step
                pad = int(font_size * 0.28)
                draw.rounded_rectangle(
                    (x - pad, margin_y - pad, x + font_size + pad, margin_y + col_h + pad // 2),
                    radius=int(font_size * 0.32),
                    fill=(12, 16, 22, 168),
                )

            y = margin_y
            for raw_ch in col_chars:
                disp_ch, corner_offset = map_vertical_char(raw_ch, font)
                dx_off = int(font_size * 0.34) if corner_offset else 0
                dy_off = -int(font_size * 0.22) if corner_offset else 0
                cb = draw.textbbox((0, 0), disp_ch, font=font)
                cw = cb[2] - cb[0]
                cx = int(round(x + (font_size - cw) / 2.0 - cb[0])) + dx_off
                cy = y + dy_off
                draw_text_with_style(
                    draw,
                    (cx, cy),
                    disp_ch,
                    font,
                    color,
                    shadow_color,
                    backdrop,
                    stroke_width,
                    stroke_color,
                )
                stroke_pad = max(3, stroke_width + 2)
                min_x = min(min_x, x - stroke_pad)
                min_y = min(min_y, y - stroke_pad)
                max_x = max(max_x, x + font_size + stroke_pad)
                max_y = max(max_y, y + font_size + stroke_pad)
                y += char_step
        if max_x > min_x and max_y > min_y:
            content_bbox = (min_x, min_y, max_x, max_y)
    else:
        avail_left = int(sub.get("margin_left", safe["left"]))
        avail_right = width - int(sub.get("margin_right", safe["right"]))
        avail_w = max(220, avail_right - avail_left)
        max_text_w = int(avail_w * float(sub.get("max_width_ratio", 0.92 if is_portrait else 0.86)))

        pri_lines = wrap_text_lines(draw, text, font, max_text_w)
        sec_lines = wrap_text_lines(draw, secondary_text, sec_font, max_text_w) if secondary_text else []

        pri_gap = int(font_size * 0.24)
        sec_gap = int(sec_font_size * 0.22)

        pri_metrics = [draw.textbbox((0, 0), ln, font=font) for ln in pri_lines]
        sec_metrics = [draw.textbbox((0, 0), ln, font=sec_font) for ln in sec_lines]
        spk_box = draw.textbbox((0, 0), speaker, font=spk_font) if speaker else None

        pri_heights = [max(font_size, m[3] - m[1]) for m in pri_metrics]
        sec_heights = [max(sec_font_size, m[3] - m[1]) for m in sec_metrics]
        max_line_w = max(
            [m[2] - m[0] for m in pri_metrics]
            + ([m[2] - m[0] for m in sec_metrics] if sec_metrics else [0])
            + ([spk_box[2] - spk_box[0] + 28] if spk_box else [0])
        )

        block_h = sum(pri_heights) + max(0, len(pri_heights) - 1) * pri_gap
        if sec_heights:
            block_h += int(font_size * 0.24) + sum(sec_heights) + max(0, len(sec_heights) - 1) * sec_gap
        if spk_box:
            block_h += (spk_box[3] - spk_box[1]) + 18

        bottom_margin = int(sub.get("margin_bottom", safe["bottom"]))
        y_bottom = height - bottom_margin
        y_top = max(safe["top"], y_bottom - block_h)

        # Center inside the safe horizontal span [avail_left, avail_right]
        zone_center_x = avail_left + avail_w // 2
        pad_x = int(font_size * 0.56)
        pad_y = int(font_size * 0.34)
        pill_x0 = max(avail_left - 8, zone_center_x - max_line_w // 2 - pad_x)
        pill_x1 = min(avail_right + 8, zone_center_x + max_line_w // 2 + pad_x)
        pill_y0 = max(safe["top"] - 8, y_top - pad_y)
        pill_y1 = min(height - safe["bottom"] + pad_y, y_top + block_h + pad_y)

        if backdrop == "scrim":
            bg_layer = Image.new("RGBA", (width, height), (0, 0, 0, 0))
            bg_draw = ImageDraw.Draw(bg_layer)
            scrim_top = max(0, pill_y0 - int(height * 0.06))
            scrim_bot = height
            span = max(1, scrim_bot - scrim_top)
            for sy in range(scrim_top, scrim_bot):
                ratio = (sy - scrim_top) / float(span)
                alpha = int(165 * (ratio ** 1.25))
                bg_draw.line([(0, sy), (width, sy)], fill=(8, 12, 18, alpha))
            img = Image.alpha_composite(img, bg_layer)
        elif backdrop == "pill":
            bg_layer = Image.new("RGBA", (width, height), (0, 0, 0, 0))
            bg_draw = ImageDraw.Draw(bg_layer)
            pill_fill = tuple(sub.get("pill_color", [12, 16, 24, 182]))
            pill_border = tuple(sub.get("pill_border_color", [255, 255, 255, 42]))
            bg_draw.rounded_rectangle(
                (pill_x0, pill_y0, pill_x1, pill_y1),
                radius=int(font_size * 0.42),
                fill=pill_fill,
                outline=pill_border,
                width=2,
            )
            img = Image.alpha_composite(img, bg_layer)

        cur_y = y_top
        if spk_box:
            badge_layer = Image.new("RGBA", (width, height), (0, 0, 0, 0))
            badge_draw = ImageDraw.Draw(badge_layer)
            sw = spk_box[2] - spk_box[0]
            sh = spk_box[3] - spk_box[1]
            sx = zone_center_x - sw // 2 if align == "center" else pill_x0 + pad_x
            badge_draw.rounded_rectangle(
                (sx - 14, cur_y - 4, sx + sw + 14, cur_y + sh + 6),
                radius=8,
                fill=(accent_color[0], accent_color[1], accent_color[2], 46),
                outline=(accent_color[0], accent_color[1], accent_color[2], 200),
                width=1,
            )
            img = Image.alpha_composite(img, badge_layer)
            txt_layer_spk = Image.new("RGBA", (width, height), (0, 0, 0, 0))
            ImageDraw.Draw(txt_layer_spk).text((sx - spk_box[0], cur_y - spk_box[1]), speaker, font=spk_font, fill=accent_color)
            img = Image.alpha_composite(img, txt_layer_spk)
            cur_y += sh + 18

        txt_layer = Image.new("RGBA", (width, height), (0, 0, 0, 0))
        draw = ImageDraw.Draw(txt_layer)

        for ln, mb, lh in zip(pri_lines, pri_metrics, pri_heights):
            lw = mb[2] - mb[0]
            lx = ((zone_center_x - lw // 2) if align == "center" else (pill_x0 + pad_x)) - mb[0]
            draw_text_with_style(
                draw,
                (lx, cur_y - mb[1]),
                ln,
                font,
                color,
                shadow_color,
                backdrop,
                stroke_width,
                stroke_color,
            )
            cur_y += lh + pri_gap

        if sec_lines:
            cur_y += int(font_size * 0.20) - pri_gap
            for ln, mb, lh in zip(sec_lines, sec_metrics, sec_heights):
                lw = mb[2] - mb[0]
                lx = ((zone_center_x - lw // 2) if align == "center" else (pill_x0 + pad_x)) - mb[0]
                draw_text_with_style(
                    draw,
                    (lx, cur_y - mb[1]),
                    ln,
                    sec_font,
                    sec_color,
                    shadow_color,
                    backdrop,
                    max(0, stroke_width - 1),
                    stroke_color,
                )
                cur_y += lh + sec_gap

        img = Image.alpha_composite(img, txt_layer)
        content_bbox = (pill_x0, pill_y0, pill_x1, pill_y1)

    img.save(out_path, format="PNG")
    return content_bbox or img.getbbox()


def clamp_adjacent_subtitles(subtitles: list[dict[str, Any]], min_gap: float = 0.05) -> None:
    """Automatically clamp tail bleed of sequential subtitles in the same display zone."""
    indexed = sorted(enumerate(subtitles), key=lambda kv: (float(kv[1]["start"]), kv[0]))
    for pos in range(len(indexed) - 1):
        _, sub_a = indexed[pos]
        _, sub_b = indexed[pos + 1]
        sa, ea = float(sub_a["start"]), float(sub_a["end"])
        sb = float(sub_b["start"])
        mode_a = sub_a.get("mode", "horizontal")
        mode_b = sub_b.get("mode", "horizontal")
        # Preserve intentional multi-column vertical poetry staggered overlaps
        if mode_a == "vertical" and mode_b == "vertical":
            if sub_a.get("align", "left") == sub_b.get("align", "left") and int(sub_a.get("column_index", 0)) != int(sub_b.get("column_index", 0)):
                continue
        # Only clamp sequential cues (sa + 0.15 < sb), never simultaneous cues sharing identical start
        if sa + 0.15 < sb and ea > sb - min_gap:
            sub_a["end"] = round(max(sa + 0.15, sb - min_gap), 3)


def check_subtitle_overlaps(entries: list[tuple[dict[str, Any], tuple[int, int, int, int] | None]]) -> None:
    for i in range(len(entries)):
        sub_a, box_a = entries[i]
        if not box_a:
            continue
        sa, ea = float(sub_a["start"]), float(sub_a["end"])
        for j in range(i + 1, len(entries)):
            sub_b, box_b = entries[j]
            if not box_b:
                continue
            sb, eb = float(sub_b["start"]), float(sub_b["end"])
            if sa < eb and sb < ea:
                ix0 = max(box_a[0], box_b[0])
                iy0 = max(box_a[1], box_b[1])
                ix1 = min(box_a[2], box_b[2])
                iy1 = min(box_a[3], box_b[3])
                if ix1 > ix0 and iy1 > iy0:
                    raise ValueError(
                        f"Subtitle overlap detected between '{sub_a.get('text')}' {box_a} "
                        f"and '{sub_b.get('text')}' {box_b} during {max(sa, sb):.2f}s-{min(ea, eb):.2f}s"
                    )


def _fmt_srt_time(seconds: float) -> str:
    ms_total = max(0, int(round(seconds * 1000)))
    hh = ms_total // 3_600_000
    rem = ms_total % 3_600_000
    mm = rem // 60_000
    rem %= 60_000
    ss = rem // 1000
    ms = rem % 1000
    return f"{hh:02d}:{mm:02d}:{ss:02d},{ms:03d}"


def _fmt_vtt_time(seconds: float) -> str:
    return _fmt_srt_time(seconds).replace(",", ".")


def export_subtitles_srt(subtitles: list[dict[str, Any]], out_srt: Path) -> None:
    ordered = sorted(subtitles, key=lambda s: (float(s["start"]), float(s["end"])))
    blocks: list[str] = []
    for idx, sub in enumerate(ordered, start=1):
        st = _fmt_srt_time(float(sub["start"]))
        en = _fmt_srt_time(float(sub["end"]))
        pri = str(sub.get("text", "")).strip()
        spk = str(sub.get("speaker", "")).strip()
        sec = str(sub.get("secondary_text", "") or sub.get("translation", "")).strip()
        head = f"[{spk}] {pri}" if spk else pri
        body = f"{head}\n{sec}" if sec else head
        blocks.append(f"{idx}\n{st} --> {en}\n{body}")
    out_srt.parent.mkdir(parents=True, exist_ok=True)
    out_srt.write_text("\n\n".join(blocks) + ("\n" if blocks else ""), encoding="utf-8")


def export_subtitles_vtt(subtitles: list[dict[str, Any]], out_vtt: Path) -> None:
    ordered = sorted(subtitles, key=lambda s: (float(s["start"]), float(s["end"])))
    blocks: list[str] = ["WEBVTT"]
    for idx, sub in enumerate(ordered, start=1):
        st = _fmt_vtt_time(float(sub["start"]))
        en = _fmt_vtt_time(float(sub["end"]))
        pri = str(sub.get("text", "")).strip()
        spk = str(sub.get("speaker", "")).strip()
        sec = str(sub.get("secondary_text", "") or sub.get("translation", "")).strip()
        head = f"[{spk}] {pri}" if spk else pri
        body = f"{head}\n{sec}" if sec else head
        blocks.append(f"{idx}\n{st} --> {en}\n{body}")
    out_vtt.parent.mkdir(parents=True, exist_ok=True)
    out_vtt.write_text("\n\n".join(blocks) + "\n", encoding="utf-8")


def collect_required_glyphs(spec: dict[str, Any]) -> str:
    chunks: list[str] = []
    for clip in spec.get("clips", []):
        if clip.get("type") == "title_card":
            for k in ("kicker", "title", "subtitle"):
                if clip.get(k):
                    chunks.append(str(clip[k]))
    for sub in spec.get("subtitles", []):
        for k in ("speaker", "text", "secondary_text", "translation"):
            if sub.get(k):
                chunks.append(str(sub[k]))
    return "".join(chunks) or "春眠不覺曉處處聞啼鳥"


def build_ffmpeg_command(
    spec: dict[str, Any],
    base_dir: Path,
    work_dir: Path,
    output_path: Path,
) -> list[str]:
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise RuntimeError("ffmpeg is required")

    width = int(spec.get("width", 1920))
    height = int(spec.get("height", 1080))
    fps = int(spec.get("fps", 24))
    clips = spec.get("clips", [])
    if not clips:
        raise ValueError("timeline.json must include at least one clip")

    # Deep-copy subtitle dicts so adjacent-cue clamping does not mutate caller unexpectedly unless exported
    subtitles: list[dict[str, Any]] = [dict(s) for s in spec.get("subtitles", [])]
    if subtitles and spec.get("clamp_adjacent_subtitles", True):
        clamp_adjacent_subtitles(subtitles, min_gap=float(spec.get("min_subtitle_gap", 0.05)))
    spec["_resolved_subtitles"] = subtitles

    narration = spec.get("narration")
    bgm = spec.get("bgm")
    tail_fade = float(spec.get("tail_fade_seconds", 0.0))
    default_weight = spec.get("font_weight", "Bold")
    default_backdrop = spec.get("subtitle_backdrop")
    safe_zone_preset = spec.get("safe_zone")

    needs_font = bool(subtitles) or any(c.get("type") == "title_card" for c in clips)
    font_path: Path | None = None
    font_index: int = 0
    if needs_font:
        font_path, font_index = discover_font(
            spec.get("font_path"),
            list(spec.get("font_preferences", DEFAULT_FONT_PREFERENCES)),
            required_text=collect_required_glyphs(spec),
        )

    inputs: list[str] = []
    clip_infos: list[dict[str, Any]] = []
    for idx, clip in enumerate(clips):
        raw_type = str(clip.get("type", "")).strip().lower()
        trans = str(clip.get("transition", "cut")).strip().lower()
        if trans not in ALLOWED_TRANSITIONS:
            raise ValueError(f"Unsupported transition '{trans}' on clip {idx}. Allowed: {sorted(ALLOWED_TRANSITIONS)}")
        trans_dur = float(clip.get("transition_duration", 0.7 if trans != "cut" else 0.0))
        audio_offset = float(clip.get("audio_offset", 0.0))
        crop_bottom_ratio = float(clip.get("crop_bottom_ratio", 0.0))
        if not (0.0 <= crop_bottom_ratio <= 0.35):
            raise ValueError(f"crop_bottom_ratio ({crop_bottom_ratio}) on clip {idx} must be within [0.0, 0.35]")
        if idx == 0:
            trans = "cut"
            trans_dur = 0.0
            audio_offset = 0.0

        if raw_type == "title_card":
            assert font_path is not None
            dur = float(clip.get("duration", 3.2))
            raw_motion = str(clip.get("motion", "gentle_push")).strip().lower()
            if raw_motion not in ALLOWED_STILL_MOTIONS:
                raise ValueError(f"Unsupported still motion '{raw_motion}'. Allowed: {sorted(ALLOWED_STILL_MOTIONS)}")
            motion = STILL_MOTION_ALIASES[raw_motion]
            card_png = work_dir / f"title_card_{idx:03d}.png"
            render_title_card_png(clip, base_dir, width, height, font_path, font_index, card_png, default_weight=default_weight)
            if motion in ("gentle_push", "gentle_pull"):
                inputs.extend(["-i", str(card_png)])
            else:
                inputs.extend(["-loop", "1", "-t", f"{dur + 0.5:.3f}", "-framerate", str(fps), "-i", str(card_png)])
            clip_infos.append(
                {
                    "input_idx": idx,
                    "kind": "still",
                    "motion": motion,
                    "start": 0.0,
                    "duration": dur,
                    "source_duration": dur,
                    "transition": trans,
                    "transition_duration": trans_dur,
                    "audio_offset": audio_offset,
                    "crop_bottom_ratio": 0.0,
                    "has_audio": False,
                    "ambience_volume": 0.0,
                    "ambience_highpass": 0.0,
                }
            )
            continue

        clip_path = (base_dir / clip["path"]).resolve()
        if not clip_path.is_file():
            raise FileNotFoundError(f"Clip not found: {clip_path}")

        is_image = (raw_type == "image") or (clip_path.suffix.lower() in IMAGE_EXTENSIONS)
        if is_image:
            dur = float(clip.get("duration", 4.0))
            raw_motion = str(clip.get("motion", "none")).strip().lower()
            if raw_motion not in ALLOWED_STILL_MOTIONS:
                raise ValueError(f"Unsupported still motion '{raw_motion}'. Allowed: {sorted(ALLOWED_STILL_MOTIONS)}")
            motion = STILL_MOTION_ALIASES[raw_motion]
            if motion in ("gentle_push", "gentle_pull"):
                inputs.extend(["-i", str(clip_path)])
            else:
                inputs.extend(["-loop", "1", "-t", f"{dur + 0.5:.3f}", "-framerate", str(fps), "-i", str(clip_path)])
            clip_infos.append(
                {
                    "input_idx": idx,
                    "kind": "still",
                    "motion": motion,
                    "start": 0.0,
                    "duration": dur,
                    "source_duration": dur,
                    "transition": trans,
                    "transition_duration": trans_dur,
                    "audio_offset": audio_offset,
                    "crop_bottom_ratio": crop_bottom_ratio,
                    "has_audio": False,
                    "ambience_volume": 0.0,
                    "ambience_highpass": 0.0,
                }
            )
        else:
            meta = probe_media(clip_path)
            vid_dur = float(meta["video_duration"])
            start = float(clip.get("start", 0.0))
            if start < 0.0 or (vid_dur > 0.0 and start >= vid_dur - 0.04):
                raise ValueError(
                    f"Clip {idx} ({clip['path']}) start={start:.3f}s is outside video stream duration={vid_dur:.3f}s"
                )
            avail_vid = max(0.05, vid_dur - start) if vid_dur > 0.0 else 0.1
            if "duration" in clip and clip["duration"] is not None:
                req_dur = float(clip["duration"])
                if vid_dur > 0.0 and req_dur > avail_vid + 0.10:
                    raise ValueError(
                        f"Clip {idx} ({clip['path']}) requested start={start:.3f}s + duration={req_dur:.3f}s "
                        f"exceeds video stream duration={vid_dur:.3f}s"
                    )
                # Auto-clamp minor container audio-packet slack (e.g. omni-1.2-flash 7.04s fmt vs 7.00s video)
                dur = min(req_dur, avail_vid) if vid_dur > 0.0 else req_dur
            else:
                dur = avail_vid
            inputs.extend(["-i", str(clip_path)])
            clip_infos.append(
                {
                    "input_idx": idx,
                    "kind": "video",
                    "motion": "none",
                    "start": start,
                    "duration": dur,
                    "source_duration": vid_dur,
                    "transition": trans,
                    "transition_duration": trans_dur,
                    "audio_offset": audio_offset,
                    "crop_bottom_ratio": crop_bottom_ratio,
                    "has_audio": meta["has_audio"],
                    "ambience_volume": clip.get("ambience_volume"),
                    "ambience_highpass": float(clip.get("ambience_highpass", 0.0)),
                }
            )

    # Pre-calculate exact master picture intervals & enforce transition_duration < min(prev_dur, cur_dur)
    pic_intervals: list[tuple[float, float]] = []
    if clip_infos[0]["duration"] <= 0.0:
        raise ValueError(f"Clip 0 duration must be positive (got {clip_infos[0]['duration']})")
    running_dur = clip_infos[0]["duration"]
    pic_intervals.append((0.0, running_dur))
    for i in range(1, len(clip_infos)):
        c = clip_infos[i]
        prev_c = clip_infos[i - 1]
        if c["duration"] <= 0.0:
            raise ValueError(f"Clip {i} duration must be positive (got {c['duration']})")
        td = c["transition_duration"] if c["transition"] != "cut" else 0.0
        if c["transition"] != "cut":
            min_adj = min(prev_c["duration"], c["duration"], running_dur)
            if td <= 0.0 or td >= min_adj:
                raise ValueError(
                    f"transition_duration ({td:.3f}s) on clip {i} must satisfy 0 < transition_duration < "
                    f"min(prev_duration={prev_c['duration']:.3f}s, next_duration={c['duration']:.3f}s)"
                )
        if c["transition"] == "cut" or td <= 0.0:
            p_st = running_dur
            running_dur += c["duration"]
        else:
            p_st = max(0.0, running_dur - td)
            running_dur = p_st + c["duration"]
        pic_intervals.append((p_st, running_dur))
    total_dur = running_dur

    next_input = len(clip_infos)
    narration_idx: int | None = None
    if narration and narration.get("path"):
        narr_path = (base_dir / narration["path"]).resolve()
        if not narr_path.is_file():
            raise FileNotFoundError(f"Narration file not found: {narr_path}")
        inputs.extend(["-i", str(narr_path)])
        narration_idx = next_input
        next_input += 1

    bgm_idx: int | None = None
    bgm_meta: dict[str, Any] = {"duration": 0.0}
    bgm_used_stream_loop = False
    if bgm and bgm.get("path"):
        bgm_path = (base_dir / bgm["path"]).resolve()
        if not bgm_path.is_file():
            raise FileNotFoundError(f"BGM file not found: {bgm_path}")
        bgm_meta = probe_media(bgm_path)
        bgm_loop = bool(bgm.get("loop", True))
        # For very short loops requiring >6 repeats, use demuxer -stream_loop; otherwise crossfade copies
        if bgm_loop and 0.0 < bgm_meta["duration"] < total_dur:
            est_copies = math.ceil(total_dur / max(0.5, bgm_meta["duration"] * 0.85)) + 1
            if est_copies > 6 or bgm_meta["duration"] < 3.5:
                inputs.extend(["-stream_loop", str(est_copies), "-i", str(bgm_path)])
                bgm_used_stream_loop = True
            else:
                inputs.extend(["-i", str(bgm_path)])
        else:
            inputs.extend(["-i", str(bgm_path)])
        bgm_idx = next_input
        next_input += 1

    sub_entries: list[tuple[int, dict[str, Any]]] = []
    if subtitles:
        assert font_path is not None
        # Auto-infer group reference font size across simultaneous vertical columns sharing alignment
        for i_s, sub_a in enumerate(subtitles):
            if str(sub_a.get("mode", "horizontal")) != "vertical":
                continue
            sa, ea = float(sub_a["start"]), float(sub_a["end"])
            align_a = str(sub_a.get("align", "left"))
            max_fs = int(sub_a.get("font_size", 56))
            for j_s, sub_b in enumerate(subtitles):
                if i_s == j_s or str(sub_b.get("mode", "horizontal")) != "vertical":
                    continue
                if str(sub_b.get("align", "left")) != align_a:
                    continue
                sb, eb = float(sub_b["start"]), float(sub_b["end"])
                if sa < eb and sb < ea:
                    max_fs = max(max_fs, int(sub_b.get("font_size", 56)))
            sub_a["_group_ref_font_size"] = max_fs

        rendered_boxes: list[tuple[dict[str, Any], tuple[int, int, int, int] | None]] = []
        for s_idx, sub in enumerate(subtitles):
            png_path = work_dir / f"sub_{s_idx:03d}.png"
            bbox = render_subtitle_png(
                sub,
                width,
                height,
                font_path,
                font_index,
                png_path,
                default_weight=default_weight,
                default_backdrop=default_backdrop,
                safe_zone_preset=safe_zone_preset,
            )
            rendered_boxes.append((sub, bbox))
            inputs.extend(["-loop", "1", "-i", str(png_path)])
            sub_entries.append((next_input, sub))
            next_input += 1
        check_subtitle_overlaps(rendered_boxes)

    filters: list[str] = []

    # 1. Normalize each video/still clip (anti-jitter Lanczos + shimmer-free oversampled still motion)
    has_external_mix = (narration_idx is not None) or (bgm_idx is not None)
    default_amb_vol = 0.30 if has_external_mix else 1.0
    has_jl_cuts = any(abs(c["audio_offset"]) >= 1e-3 for c in clip_infos)

    for i, c in enumerate(clip_infos):
        dur = c["duration"]
        cbr = float(c.get("crop_bottom_ratio", 0.0))
        pre_crop = ""
        if cbr > 1e-4:
            keep = 1.0 - cbr
            pre_crop = (
                f"crop=w='trunc(iw*{keep:.4f}/2)*2':"
                f"h='trunc(ih*{keep:.4f}/2)*2':"
                f"x='trunc((iw-ow)/2)':y=0,"
            )
        if c["kind"] == "still" and c["motion"] in ("gentle_push", "gentle_pull"):
            # 3x oversampled zoompan -> Lanczos downsample eliminates 1px rounding shimmer
            ow, oh = width * 3, height * 3
            n_frames = max(2, int(round(dur * fps)))
            z_expr = (
                f"1.0+0.045*on/{n_frames}"
                if c["motion"] == "gentle_push"
                else f"1.045-0.045*on/{n_frames}"
            )
            v_chain = (
                f"[{c['input_idx']}:v]{pre_crop}"
                f"scale={ow}:{oh}:flags=lanczos:force_original_aspect_ratio=increase,"
                f"crop={ow}:{oh},"
                f"zoompan=z='{z_expr}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n_frames}:s={ow}x{oh}:fps={fps},"
                f"scale={width}:{height}:flags=lanczos:out_range=tv,"
                f"trim=duration={dur:.3f},setpts=PTS-STARTPTS,settb=AVTB,setsar=1,format=yuv420p,setparams=range=tv[v{i}]"
            )
        elif c["kind"] == "still" and c["motion"] in ("pan_right", "pan_left"):
            # 3x oversampled sub-pixel continuous pan -> Lanczos downsample
            ow, oh = width * 3, height * 3
            pad_w = int(ow * 1.08)
            pad_h = int(oh * 1.04)
            span_x = pad_w - ow
            y_off = (pad_h - oh) // 2
            x_expr = f"{span_x}*(t/{dur:.3f})" if c["motion"] == "pan_right" else f"{span_x}*(1-t/{dur:.3f})"
            v_chain = (
                f"[{c['input_idx']}:v]"
                f"trim=start=0:duration={dur:.3f},setpts=PTS-STARTPTS,{pre_crop}"
                f"scale={pad_w}:{pad_h}:flags=lanczos:force_original_aspect_ratio=increase,"
                f"crop={pad_w}:{pad_h},"
                f"crop=w={ow}:h={oh}:x='{x_expr}':y={y_off},"
                f"scale={width}:{height}:flags=lanczos:out_range=tv,"
                f"fps={fps},settb=AVTB,setsar=1,format=yuv420p,setparams=range=tv[v{i}]"
            )
        else:
            v_chain = (
                f"[{c['input_idx']}:v]"
                f"trim=start={c['start']:.3f}:duration={dur:.3f},"
                f"setpts=PTS-STARTPTS,{pre_crop}"
                f"scale={width}:{height}:flags=lanczos:force_original_aspect_ratio=increase:out_range=tv,"
                f"crop={width}:{height},"
                f"fps={fps},settb=AVTB,setsar=1,format=yuv420p,setparams=range=tv[v{i}]"
            )
        filters.append(v_chain)

        if not has_jl_cuts:
            vol = float(c["ambience_volume"]) if c["ambience_volume"] is not None else default_amb_vol
            hp = f",highpass=f={c['ambience_highpass']:.1f}" if c["ambience_highpass"] > 0 else ""
            if c["has_audio"] and vol > 0.0:
                mf = min(0.015, dur * 0.2)
                micro_in = f",afade=t=in:st=0:d={mf:.3f}" if (i > 0 and c["transition"] == "cut") else ""
                next_is_cut = (i + 1 < len(clip_infos)) and (clip_infos[i + 1]["transition"] == "cut")
                micro_out = f",afade=t=out:st={max(0.0, dur - mf):.3f}:d={mf:.3f}" if next_is_cut else ""
                a_chain = (
                    f"[{c['input_idx']}:a]"
                    f"atrim=start={c['start']:.3f}:duration={dur:.3f},"
                    f"asetpts=PTS-STARTPTS,"
                    f"aformat=sample_rates=48000:channel_layouts=stereo{hp},"
                    f"apad=whole_dur={dur:.3f},atrim=duration={dur:.3f},"
                    f"volume={vol:.3f}{micro_in}{micro_out}[a{i}]"
                )
            else:
                a_chain = (
                    f"anullsrc=r=48000:cl=stereo,"
                    f"atrim=duration={dur:.3f},asetpts=PTS-STARTPTS[a{i}]"
                )
            filters.append(a_chain)

    # 2. Chain video transitions and either standard audio chain or frame-accurate J/L-cut split-edit chain
    cur_v = "v0"
    cur_a = "a0"
    v_running = clip_infos[0]["duration"]

    for i in range(1, len(clip_infos)):
        c = clip_infos[i]
        trans = c["transition"]
        td = c["transition_duration"]
        out_v = f"vc{i}"
        out_a = f"ac{i}"

        if trans == "cut" or td <= 0.0:
            filters.append(f"[{cur_v}][v{i}]concat=n=2:v=1:a=0[{out_v}]")
            if not has_jl_cuts:
                filters.append(f"[{cur_a}][a{i}]concat=n=2:v=0:a=1[{out_a}]")
            v_running += c["duration"]
        else:
            # Map 'dissolve' and 'xfade' to FFmpeg's smooth optical alpha cross-dissolve ('fade'),
            # avoiding FFmpeg's salt-and-pepper pixel-dither 'dissolve' filter.
            xfade_name = "fade" if trans in ("xfade", "dissolve") else trans
            offset = max(0.0, v_running - td)
            filters.append(
                f"[{cur_v}][v{i}]xfade=transition={xfade_name}:duration={td:.3f}:offset={offset:.3f}[{out_v}]"
            )
            if not has_jl_cuts:
                filters.append(
                    f"[{cur_a}][a{i}]acrossfade=d={td:.3f}:c1=tri:c2=tri[{out_a}]"
                )
            v_running += c["duration"] - td

        cur_v = out_v
        if not has_jl_cuts:
            cur_a = out_a

    if has_jl_cuts:
        # Frame-accurate J/L-cut master ambience bus preserving within-clip A/V lip/action sync
        aud_windows = [[p0, p1] for (p0, p1) in pic_intervals]
        ramps = [0.08] * len(clip_infos)
        for i in range(1, len(clip_infos)):
            c = clip_infos[i]
            td = c["transition_duration"] if c["transition"] != "cut" else 0.0
            ramp = max(0.08, td)
            ramps[i] = ramp
            p_cut = pic_intervals[i][0]
            min_b = pic_intervals[i - 1][0] + 0.12
            max_b = pic_intervals[i][1] - 0.12
            t_bound = min(max(p_cut + c["audio_offset"], min_b), max_b)
            aud_windows[i - 1][1] = min(total_dur, t_bound + ramp * 0.5)
            aud_windows[i][0] = max(0.0, t_bound - ramp * 0.5)

        jl_labels: list[str] = []
        for i, c in enumerate(clip_infos):
            m_st, m_en = aud_windows[i]
            seg_dur = max(0.08, m_en - m_st)
            vol = float(c["ambience_volume"]) if c["ambience_volume"] is not None else default_amb_vol
            hp = f",highpass=f={c['ambience_highpass']:.1f}" if c["ambience_highpass"] > 0 else ""
            lbl = f"ajl{i}"
            if c["has_audio"] and vol > 0.0:
                delta = m_st - pic_intervals[i][0]
                src_st = max(0.0, c["start"] + delta)
                lead_pad = max(0.0, -(c["start"] + delta))
                fade_in = f",afade=t=in:st=0:d={min(ramps[i], seg_dur * 0.45):.3f}" if i > 0 else ""
                fade_out = (
                    f",afade=t=out:st={max(0.0, seg_dur - min(ramps[i + 1], seg_dur * 0.45)):.3f}:d={min(ramps[i + 1], seg_dur * 0.45):.3f}"
                    if i + 1 < len(clip_infos)
                    else ""
                )
                delay_ms = max(0, int(round((m_st + lead_pad) * 1000)))
                delay_flt = f",adelay={delay_ms}:all=1,asetpts=N/SR/TB" if delay_ms > 0 else ""
                filters.append(
                    f"[{c['input_idx']}:a]"
                    f"atrim=start={src_st:.3f}:duration={max(0.05, seg_dur - lead_pad):.3f},"
                    f"asetpts=PTS-STARTPTS,"
                    f"aformat=sample_rates=48000:channel_layouts=stereo{hp},"
                    f"volume={vol:.3f}{fade_in}{fade_out}{delay_flt},"
                    f"apad=whole_dur={total_dur:.3f},atrim=duration={total_dur:.3f},asetpts=N/SR/TB[{lbl}]"
                )
            else:
                filters.append(
                    f"anullsrc=r=48000:cl=stereo,atrim=duration={total_dur:.3f},asetpts=N/SR/TB[{lbl}]"
                )
            jl_labels.append(f"[{lbl}]")
        if len(jl_labels) == 1:
            cur_a = "ajl0"
        else:
            filters.append(f"{''.join(jl_labels)}amix=inputs={len(jl_labels)}:duration=first:normalize=0[ajlmix]")
            cur_a = "ajlmix"

    # 3. Overlay PNG subtitles with smooth alpha fade-in / fade-out
    for idx_in_list, (inp_idx, sub) in enumerate(sub_entries):
        st = float(sub["start"])
        en = float(sub["end"])
        dur = max(0.1, en - st)
        fi = min(float(sub.get("fade_in", 0.32)), dur * 0.45)
        fo = min(float(sub.get("fade_out", 0.32)), dur * 0.45)
        fo_start = max(0.0, dur - fo)
        sl = f"sub{idx_in_list}"
        ov = f"vsub{idx_in_list}"
        filters.append(
            f"[{inp_idx}:v]trim=duration={dur:.3f},format=rgba,"
            f"fade=t=in:st=0:d={fi:.3f}:alpha=1,"
            f"fade=t=out:st={fo_start:.3f}:d={fo:.3f}:alpha=1,"
            f"setpts=PTS-STARTPTS+{st:.3f}/TB[{sl}]"
        )
        filters.append(
            f"[{cur_v}][{sl}]overlay=0:0:eof_action=pass:shortest=0[{ov}]"
        )
        cur_v = ov

    # 4. Tail video fade-out + broadcast TV-range yuv420p lock
    if tail_fade > 0.0 and total_dur > tail_fade:
        fade_st = total_dur - tail_fade
        filters.append(
            f"[{cur_v}]fade=t=out:st={fade_st:.3f}:d={tail_fade:.3f},format=yuv420p,setparams=range=tv[vfinal]"
        )
        cur_v = "vfinal"
    else:
        filters.append(f"[{cur_v}]format=yuv420p,setparams=range=tv[vfinal]")
        cur_v = "vfinal"

    # 5. Audio mixing (ambience + loudness-calibrated narration before sidechain split + seamlessly looped & ducked BGM)
    mix_inputs = [f"[{cur_a}]"]
    if narration_idx is not None:
        narr_vol = float(narration.get("volume", 1.0))
        narr_delay_ms = int(round(float(narration.get("start_offset", 0.0)) * 1000))
        narr_delay_flt = f"adelay={narr_delay_ms}:all=1,asetpts=N/SR/TB," if narr_delay_ms > 0 else "asetpts=N/SR/TB,"
        narr_ln_enabled = bool(narration.get("loudnorm", True))
        narr_target_i = float(narration.get("target_i", -16.0))
        narr_ln_flt = (
            f"loudnorm=I={narr_target_i:.1f}:TP=-1.5:LRA=11.0,aresample=48000,"
            if narr_ln_enabled
            else ""
        )
        filters.append(
            f"[{narration_idx}:a]{narr_ln_flt}aformat=sample_rates=48000:channel_layouts=stereo,"
            f"{narr_delay_flt}volume={narr_vol:.3f},apad=whole_dur={total_dur:.3f},"
            f"atrim=duration={total_dur:.3f},asetpts=N/SR/TB[narr_raw]"
        )
        if bgm_idx is not None and bgm.get("ducking", {}).get("enabled", True):
            filters.append("[narr_raw]asplit=2[narr_mix][narr_sc]")
            mix_inputs.append("[narr_mix]")
        else:
            mix_inputs.append("[narr_raw]")

    if bgm_idx is not None:
        bgm_vol = float(bgm.get("volume", 0.30))
        bgm_loop = bool(bgm.get("loop", True))
        bgm_dur = float(bgm_meta.get("duration", 0.0))
        loop_xf = float(bgm.get("loop_crossfade", 1.2))

        if bgm_loop and not bgm_used_stream_loop and 3.5 <= bgm_dur < total_dur:
            eff_step = max(1.0, bgm_dur - loop_xf)
            n_copies = max(2, math.ceil((total_dur + loop_xf) / eff_step))
            split_lbls = "".join(f"[bgms{k}]" for k in range(n_copies))
            filters.append(
                f"[{bgm_idx}:a]aformat=sample_rates=48000:channel_layouts=stereo,"
                f"atrim=duration={bgm_dur:.3f},asetpts=PTS-STARTPTS,asplit={n_copies}{split_lbls}"
            )
            cur_bgm_lbl = "bgms0"
            for k in range(1, n_copies):
                nxt_lbl = f"bgml{k}"
                filters.append(f"[{cur_bgm_lbl}][bgms{k}]acrossfade=d={loop_xf:.3f}:c1=tri:c2=tri[{nxt_lbl}]")
                cur_bgm_lbl = nxt_lbl
            filters.append(
                f"[{cur_bgm_lbl}]volume={bgm_vol:.3f},apad=whole_dur={total_dur:.3f},"
                f"atrim=duration={total_dur:.3f},asetpts=N/SR/TB[bgm_raw]"
            )
        else:
            filters.append(
                f"[{bgm_idx}:a]aformat=sample_rates=48000:channel_layouts=stereo,"
                f"volume={bgm_vol:.3f},apad=whole_dur={total_dur:.3f},"
                f"atrim=duration={total_dur:.3f},asetpts=N/SR/TB[bgm_raw]"
            )

        if narration_idx is not None and bgm.get("ducking", {}).get("enabled", True):
            dk = bgm.get("ducking", {})
            thr = float(dk.get("threshold", 0.03))
            rat = float(dk.get("ratio", 3.0))
            att = float(dk.get("attack", 80))
            rel = float(dk.get("release", 500))
            filters.append(
                f"[bgm_raw][narr_sc]sidechaincompress=threshold={thr}:ratio={rat}:attack={att}:release={rel}[bgm_duck]"
            )
            mix_inputs.append("[bgm_duck]")
        else:
            mix_inputs.append("[bgm_raw]")

    if len(mix_inputs) > 1:
        filters.append(
            f"{''.join(mix_inputs)}amix=inputs={len(mix_inputs)}:duration=first:normalize=0[amixed]"
        )
        cur_a = "amixed"

    # 6. Master EBU R128 loudness normalization (optional, enabled by default) + tail fade + safety limiter
    loud_cfg = spec.get("loudness", {"enabled": True})
    loud_flt = ""
    if isinstance(loud_cfg, dict) and loud_cfg.get("enabled", True):
        target_i = float(loud_cfg.get("target_i", -14.0 if height > width else -16.0))
        tp = float(loud_cfg.get("true_peak", -1.5))
        lra = float(loud_cfg.get("lra", 11.0))
        loud_flt = (
            f"loudnorm=I={target_i:.1f}:TP={tp:.1f}:LRA={lra:.1f},"
            f"aresample=48000,aformat=sample_rates=48000:channel_layouts=stereo,"
        )

    tail_a = ""
    if tail_fade > 0.0 and total_dur > tail_fade:
        tail_a = f"afade=t=out:st={total_dur - tail_fade:.3f}:d={tail_fade:.3f},"
    filters.append(f"[{cur_a}]{loud_flt}{tail_a}alimiter=limit=0.95[afinal]")

    cmd = [
        ffmpeg,
        "-y",
        *inputs,
        "-filter_complex",
        ";\n".join(filters),
        "-map",
        f"[{cur_v}]",
        "-map",
        "[afinal]",
        "-c:v",
        "libx264",
        "-preset",
        "medium",
        "-crf",
        "18",
        "-pix_fmt",
        "yuv420p",
        "-r",
        str(fps),
        "-c:a",
        "aac",
        "-b:a",
        "192k",
        "-ar",
        "48000",
        "-movflags",
        "+faststart",
        str(output_path),
    ]
    return cmd


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("timeline", type=Path, help="Path to timeline.json")
    parser.add_argument("--output", "-o", type=Path, required=True, help="Output MP4 path")
    parser.add_argument("--export-srt", type=Path, default=None, help="Optional sidecar .srt output path")
    parser.add_argument("--export-vtt", type=Path, default=None, help="Optional sidecar .vtt output path")
    parser.add_argument("--dry-run", action="store_true", help="Print FFmpeg command without encoding")
    parser.add_argument("--work-dir", type=Path, default=None, help="Optional directory for rendered PNG overlays")
    args = parser.parse_args()

    timeline_path = args.timeline.expanduser().resolve(strict=True)
    spec = json.loads(timeline_path.read_text(encoding="utf-8"))
    output_path = args.output.expanduser().resolve()
    output_path.parent.mkdir(parents=True, exist_ok=True)

    tmp_ctx = None
    if args.work_dir:
        work_dir = args.work_dir.expanduser().resolve()
        work_dir.mkdir(parents=True, exist_ok=True)
    else:
        tmp_ctx = tempfile.TemporaryDirectory(prefix="gflow_assemble_")
        work_dir = Path(tmp_ctx.name)

    try:
        cmd = build_ffmpeg_command(spec, timeline_path.parent, work_dir, output_path)
        resolved_subs = spec.get("_resolved_subtitles", spec.get("subtitles", []))

        srt_path = args.export_srt.expanduser().resolve() if args.export_srt else (
            output_path.with_suffix(".srt") if spec.get("export_srt") else None
        )
        vtt_path = args.export_vtt.expanduser().resolve() if args.export_vtt else (
            output_path.with_suffix(".vtt") if spec.get("export_vtt") else None
        )

        if args.dry_run:
            print(" ".join(cmd))
            return 0

        proc = subprocess.run(cmd, capture_output=True, text=True)
        if proc.returncode != 0:
            print(proc.stderr, file=sys.stderr)
            return proc.returncode

        if srt_path and resolved_subs:
            export_subtitles_srt(resolved_subs, srt_path)
        if vtt_path and resolved_subs:
            export_subtitles_vtt(resolved_subs, vtt_path)

        payload: dict[str, Any] = {"status": "ok", "output": str(output_path)}
        if srt_path and srt_path.is_file():
            payload["srt"] = str(srt_path)
        if vtt_path and vtt_path.is_file():
            payload["vtt"] = str(vtt_path)
        print(json.dumps(payload, ensure_ascii=False))
        return 0
    finally:
        if tmp_ctx is not None:
            tmp_ctx.cleanup()


if __name__ == "__main__":
    sys.exit(main())
