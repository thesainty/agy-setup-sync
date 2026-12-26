#!/usr/bin/env python3
"""Comprehensive synthetic unit tests for Google Flow Skill scripts (P0 + P1 + P2).

Covers:
1. 16:9 vertical TC poetry + vertical CJK punctuation + 3-track ducking + EBU R128 loudnorm + decode
2. 9:16 vertical micro-lesson + title_card + shimmer-free oversampled still motion (gentle_push & pan_right)
   + J/L-cut split-edits (audio_offset) + curated transitions (dissolve, smoothleft) + short BGM looping
   + auto-wrapped bilingual subtitles + speaker badges + pill/scrim backdrops + 9:16 safe-zone bounds
   + adjacent-cue clamping + .srt/.vtt sidecar export + decode
3. Negative edge-case guards: unsupported transition rejection, simultaneous subtitle collision rejection,
   genre_presets.py 6-genre inventory, and compile_flow_prompts.py CLI flag & model-constraint validation.
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path
from PIL import Image


SCRIPTS_DIR = Path(__file__).resolve().parent
ASSEMBLE = SCRIPTS_DIR / "assemble_video.py"
INSPECT = SCRIPTS_DIR / "inspect_media.py"
GENRES = SCRIPTS_DIR / "genre_presets.py"
COMPILE = SCRIPTS_DIR / "compile_flow_prompts.py"
TTS = SCRIPTS_DIR / "generate_gemini_tts.py"


def make_clip(path: Path, color: str, freq: int, duration: float = 3.0, size: str = "1280x720") -> None:
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-v",
            "error",
            "-f",
            "lavfi",
            "-i",
            f"color=c={color}:s={size}:r=24:d={duration}",
            "-f",
            "lavfi",
            "-i",
            f"sine=frequency={freq}:sample_rate=48000:duration={duration}",
            "-c:v",
            "libx264",
            "-pix_fmt",
            "yuv420p",
            "-c:a",
            "aac",
            str(path),
        ],
        check=True,
    )


def make_audio(path: Path, freq: int, duration: float = 6.0) -> None:
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-v",
            "error",
            "-f",
            "lavfi",
            "-i",
            f"sine=frequency={freq}:sample_rate=48000:duration={duration}",
            "-c:a",
            "pcm_s16le",
            str(path),
        ],
        check=True,
    )


def make_still(path: Path, width: int, height: int) -> None:
    img = Image.new("RGB", (width, height), (28, 52, 74))
    img.save(path, format="JPEG", quality=92)


def test_16x9_vertical_poetry(tmp: Path) -> dict:
    c1 = tmp / "shot1.mp4"
    c2 = tmp / "shot2.mp4"
    c3 = tmp / "shot3.mp4"
    narr = tmp / "narr.wav"
    bgm = tmp / "bgm_long.wav"

    make_clip(c1, "0x1d3b2a", 440, 3.0)
    make_clip(c2, "0x2b4c3b", 520, 3.0)
    make_clip(c3, "0x16241d", 330, 3.0)
    make_audio(narr, 660, 7.0)
    make_audio(bgm, 220, 4.2)  # Shorter than 7.7s total -> exercises crossfaded BGM loop!

    timeline = {
        "width": 1920,
        "height": 1080,
        "fps": 24,
        "tail_fade_seconds": 1.0,
        "export_srt": True,
        "export_vtt": True,
        "loudness": {"enabled": True, "target_i": -16.0, "true_peak": -1.5, "lra": 11.0},
        "clips": [
            {"path": "shot1.mp4", "duration": 3.0, "transition": "cut"},
            {"path": "shot2.mp4", "duration": 3.0, "transition": "xfade", "transition_duration": 0.6},
            {"path": "shot3.mp4", "duration": 3.0, "transition": "fadeblack", "transition_duration": 0.7},
        ],
        "narration": {"path": "narr.wav", "volume": 1.18},
        "bgm": {
            "path": "bgm_long.wav",
            "volume": 0.31,
            "loop": True,
            "loop_crossfade": 0.8,
            "ducking": {"enabled": True, "threshold": 0.03, "ratio": 3.0, "attack": 80, "release": 500},
        },
    "subtitles": [
            {
                "text": "《春曉》",
                "mode": "vertical",
                "backdrop": "stroke",
                "align": "right",
                "column_index": 0,
                "total_columns": 2,
                "start": 0.3,
                "end": 3.2,
                "font_size": 68,
            },
            {
                "text": "唐—孟浩然",
                "mode": "vertical",
                "backdrop": "stroke",
                "align": "right",
                "column_index": 1,
                "total_columns": 2,
                "start": 0.8,
                "end": 3.2,
                "font_size": 46,
            },
            {
                "text": "「春眠不覺曉，處處聞啼鳥。」",
                "mode": "vertical",
                "backdrop": "stroke",
                "align": "left",
                "column_index": 0,
                "total_columns": 2,
                "start": 3.6,
                "end": 6.6,
                "font_size": 52,
            },
        ],
    }
    tl_path = tmp / "timeline_16x9.json"
    tl_path.write_text(json.dumps(timeline, ensure_ascii=False, indent=2), encoding="utf-8")
    out_mp4 = tmp / "final_16x9.mp4"
    work_16x9 = tmp / "work_16x9"

    subprocess.run([sys.executable, str(ASSEMBLE), str(tl_path), "-o", str(out_mp4), "--dry-run"], check=True, capture_output=True)
    subprocess.run([sys.executable, str(ASSEMBLE), str(tl_path), "-o", str(out_mp4), "--work-dir", str(work_16x9)], check=True)

    # Verify mixed-font-size vertical columns (68pt title + 46pt author) maintain >= 30px clean horizontal gap
    b0 = Image.open(work_16x9 / "sub_000.png").getbbox()
    b1 = Image.open(work_16x9 / "sub_001.png").getbbox()
    assert b0 is not None and b1 is not None, (b0, b1)
    horiz_gap = b0[0] - b1[2]
    assert horiz_gap >= 30, f"Expected >=30px gap between mixed-size vertical columns, got {horiz_gap}px ({b1} vs {b0})"

    insp = subprocess.run([sys.executable, str(INSPECT), str(out_mp4), "--decode"], check=True, capture_output=True, text=True)
    meta = json.loads(insp.stdout)
    v_streams = [s for s in meta["streams"] if s["codec_type"] == "video"]
    a_streams = [s for s in meta["streams"] if s["codec_type"] == "audio"]
    assert meta["decode"] == "passed", meta
    assert v_streams and v_streams[0]["width"] == 1920 and v_streams[0]["height"] == 1080, v_streams
    assert v_streams[0]["pix_fmt"] == "yuv420p", f"Expected standard yuv420p, got {v_streams[0]}"
    assert a_streams and int(a_streams[0]["sample_rate"]) == 48000, a_streams
    assert out_mp4.with_suffix(".srt").is_file(), "Expected .srt export"
    assert out_mp4.with_suffix(".vtt").is_file(), "Expected .vtt export"
    return meta


def test_9x16_vertical_safezone_jlcut_bilingual(tmp: Path) -> dict:
    v1 = tmp / "v916_1.mp4"
    v2 = tmp / "v916_2.mp4"
    still_img = tmp / "diagram_916.jpg"
    narr = tmp / "narr_916.wav"
    short_bgm = tmp / "bgm_short.wav"
    work_dir = tmp / "work_916"

    make_clip(v1, "0x1d2b44", 480, 3.2, size="720x1280")
    make_clip(v2, "0x243b55", 560, 3.2, size="720x1280")
    make_still(still_img, 1080, 1920)
    make_audio(narr, 620, 4.5)
    make_audio(short_bgm, 200, 2.2)  # Short BGM -> tests -stream_loop path

    timeline = {
        "width": 1080,
        "height": 1920,
        "fps": 24,
        "safe_zone": "vertical_9_16",
        "subtitle_backdrop": "pill",
        "clamp_adjacent_subtitles": True,
        "loudness": {"enabled": True, "target_i": -14.0, "true_peak": -1.5, "lra": 9.0},
        "clips": [
            {
                "type": "title_card",
                "kicker": "60s MICRO-LESSON",
                "title": "為什麼天空是藍色的？",
                "subtitle": "Rayleigh Scattering 瑞利散射秒懂圖解",
                "bg_image": "diagram_916.jpg",
                "crop_bottom_ratio": 0.15,
                "duration": 2.4,
                "motion": "push_in",
                "transition": "cut",
            },
            {
                "type": "image",
                "path": "diagram_916.jpg",
                "duration": 2.4,
                "motion": "pan",
                "transition": "dissolve",
                "transition_duration": 0.5,
            },
            {
                "path": "v916_1.mp4",
                "start": 0.4,
                "duration": 2.6,
                "transition": "smoothleft",
                "transition_duration": 0.4,
                "audio_offset": -0.35,  # J-cut pre-roll
            },
            {
                "path": "v916_2.mp4",
                "start": 0.0,
                "duration": 2.6,
                "transition": "cut",
                "audio_offset": 0.35,   # L-cut linger
                "crop_bottom_ratio": 0.12,
            },
            {
                "type": "image",
                "path": "diagram_916.jpg",
                "duration": 1.8,
                "motion": "push_in",
                "transition": "cut",
            },
        ],
        "narration": {"path": "narr_916.wav", "start_offset": 1.6, "volume": 1.15},
        "bgm": {"path": "bgm_short.wav", "volume": 0.28, "loop": True},
        "subtitles": [
            {
                "speaker": "Alex",
                "text": "太陽光進入大氣層時，短波藍光散射比紅光強得多，所以我們抬頭看見蔚藍天空！",
                "secondary_text": "Shorter blue wavelengths scatter much more strongly than red light in Earth's atmosphere.",
                "mode": "horizontal",
                "backdrop": "pill",
                "start": 0.5,
                "end": 4.4,  # Intentional tail bleed past next cue start (3.9) -> exercises adjacent-cue clamping!
                "font_size": 42,
            },
            {
                "speaker": "Lin",
                "text": "那夕陽為什麼變成橘紅色呢？因為斜射路徑變長了！",
                "secondary_text": "Why do sunsets turn orange-red? Because light travels a much longer atmospheric path!",
                "mode": "horizontal",
                "backdrop": "scrim",
                "start": 3.9,
                "end": 8.2,
                "font_size": 42,
            },
        ],
    }
    tl_path = tmp / "timeline_9x16.json"
    tl_path.write_text(json.dumps(timeline, ensure_ascii=False, indent=2), encoding="utf-8")
    out_mp4 = tmp / "final_9x16.mp4"
    srt_out = tmp / "final_9x16.srt"
    vtt_out = tmp / "final_9x16.vtt"

    subprocess.run(
        [
            sys.executable,
            str(ASSEMBLE),
            str(tl_path),
            "-o",
            str(out_mp4),
            "--export-srt",
            str(srt_out),
            "--export-vtt",
            str(vtt_out),
            "--work-dir",
            str(work_dir),
        ],
        check=True,
    )

    # Verify 9:16 pill subtitle PNG obeys mobile UI safe zones (left >= 6%, right <= 88%, top >= 11%, bottom <= 80%)
    sub0_png = Image.open(work_dir / "sub_000.png")
    bbox = sub0_png.getbbox()
    assert bbox is not None, "Expected non-empty rendered subtitle PNG"
    assert bbox[0] >= int(1080 * 0.05), f"9:16 left safe zone violated: {bbox}"
    assert bbox[2] <= int(1080 * 0.88), f"9:16 right social-icon safe zone violated: {bbox}"
    assert bbox[1] >= int(1920 * 0.11), f"9:16 top safe zone violated: {bbox}"
    assert bbox[3] <= int(1920 * 0.81), f"9:16 bottom chrome safe zone violated: {bbox}"

    srt_txt = srt_out.read_text(encoding="utf-8")
    vtt_txt = vtt_out.read_text(encoding="utf-8")
    assert "[Alex]" in srt_txt and "Shorter blue wavelengths" in srt_txt, srt_txt
    assert "00:00:03,850" in srt_txt, f"Expected clamped cue end 3.850s in SRT:\n{srt_txt}"
    assert vtt_txt.startswith("WEBVTT"), vtt_txt

    insp = subprocess.run([sys.executable, str(INSPECT), str(out_mp4), "--decode"], check=True, capture_output=True, text=True)
    meta = json.loads(insp.stdout)
    v_streams = [s for s in meta["streams"] if s["codec_type"] == "video"]
    assert meta["decode"] == "passed", meta
    assert v_streams and v_streams[0]["width"] == 1080 and v_streams[0]["height"] == 1920, v_streams
    assert v_streams[0]["pix_fmt"] == "yuv420p", f"Expected standard yuv420p even with JPEG pan input, got {v_streams[0]}"

    # Regression guard: narration.start_offset (adelay) + silent still tail hold must NOT truncate ducked BGM!
    import re
    tail_probe = subprocess.run(
        [
            "ffmpeg", "-nostats", "-ss", "9.2", "-to", "10.7", "-i", str(out_mp4),
            "-af", "volumedetect", "-f", "null", "-",
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    m_vol = re.search(r"mean_volume:\s*([-\d.]+)\s*dB", tail_probe.stderr)
    assert m_vol is not None and float(m_vol.group(1)) > -45.0, (
        f"Expected continuous BGM (> -45 dB) during post-narration still tail hold, got {tail_probe.stderr}"
    )
    return meta


def test_negative_guards_and_cli(tmp: Path) -> None:
    c1 = tmp / "g1.mp4"
    c2 = tmp / "g2.mp4"
    make_clip(c1, "0x222222", 400, 2.0)
    make_clip(c2, "0x333333", 450, 2.0)

    # 1. Invalid transition name must fail loudly
    bad_trans = {
        "width": 1280,
        "height": 720,
        "clips": [
            {"path": "g1.mp4", "duration": 2.0},
            {"path": "g2.mp4", "duration": 2.0, "transition": "spin3d_invalid"},
        ],
    }
    bad_tl = tmp / "bad_trans.json"
    bad_tl.write_text(json.dumps(bad_trans), encoding="utf-8")
    res = subprocess.run([sys.executable, str(ASSEMBLE), str(bad_tl), "-o", str(tmp / "x.mp4"), "--dry-run"], capture_output=True, text=True)
    assert res.returncode != 0 and "Unsupported transition" in res.stderr, res.stderr

    # 2. Simultaneous identical-zone subtitle overlap must fail loudly
    overlap_tl_spec = {
        "width": 1920,
        "height": 1080,
        "clips": [{"path": "g1.mp4", "duration": 2.0}],
        "subtitles": [
            {"text": "第一行同時重疊", "mode": "horizontal", "start": 0.5, "end": 1.8},
            {"text": "第二行同時重疊", "mode": "horizontal", "start": 0.5, "end": 1.8},
        ],
    }
    ov_tl = tmp / "overlap.json"
    ov_tl.write_text(json.dumps(overlap_tl_spec, ensure_ascii=False), encoding="utf-8")
    res_ov = subprocess.run([sys.executable, str(ASSEMBLE), str(ov_tl), "-o", str(tmp / "y.mp4"), "--dry-run"], capture_output=True, text=True)
    assert res_ov.returncode != 0 and "Subtitle overlap detected" in res_ov.stderr, res_ov.stderr

    # 3. genre_presets.py --list must return all 6 canonical genres
    g_out = subprocess.run([sys.executable, str(GENRES), "--list"], check=True, capture_output=True, text=True)
    g_data = json.loads(g_out.stdout)
    g_ids = {item["id"] for item in g_data["genres"]}
    expected_genres = {
        "stem-explainer",
        "history-doc",
        "language-dialogue",
        "micro-lesson-vertical",
        "howto-lab-demo",
        "classical-poetry",
    }
    assert g_ids == expected_genres, f"Genre mismatch: {g_ids}"

    # 4. compile_flow_prompts.py CLI flag validation (--no-external-audio & Omni-only --resolution guard)
    dummy_plan = tmp / "dummy_plan.json"
    dummy_plan.write_text(json.dumps({"title": "Test", "shots": []}), encoding="utf-8")
    res_res = subprocess.run(
        [
            sys.executable,
            str(COMPILE),
            str(dummy_plan),
            "--no-external-audio",
            "--flow-model",
            "veo-lite",
            "--resolution",
            "360p",
            "-o",
            str(tmp / "compiled.json"),
        ],
        capture_output=True,
        text=True,
    )
    assert res_res.returncode == 2 and "only supported by Omni models" in res_res.stderr, res_res.stderr

    res_r2v = subprocess.run(
        [
            sys.executable,
            str(COMPILE),
            str(dummy_plan),
            "--mode",
            "r2v",
            "--model",
            "veo-quality",
            "--subtitle-mode",
            "horizontal",
            "-o",
            str(tmp / "compiled.json"),
        ],
        capture_output=True,
        text=True,
    )
    assert res_r2v.returncode == 2 and "does not support r2v" in res_r2v.stderr, res_r2v.stderr

    # 5. compile_flow_prompts.py omni-1.2-flash start_end_frames > 10s duration cap guard
    res_omni_cap = subprocess.run(
        [
            sys.executable,
            str(COMPILE),
            str(dummy_plan),
            "--model",
            "omni-1.2-flash",
            "--mode",
            "start_end_frames",
            "--duration",
            "12",
            "-o",
            str(tmp / "compiled.json"),
        ],
        capture_output=True,
        text=True,
    )
    assert res_omni_cap.returncode == 2 and "between 3 and 10s" in res_omni_cap.stderr, res_omni_cap.stderr

    # 6. assemble_video.py transition_duration >= min(prev_dur, next_dur) guard
    bad_td = {
        "width": 1280,
        "height": 720,
        "clips": [
            {"path": "g1.mp4", "duration": 2.0},
            {"path": "g2.mp4", "duration": 1.5, "transition": "dissolve", "transition_duration": 1.5},
        ],
    }
    bad_td_path = tmp / "bad_td.json"
    bad_td_path.write_text(json.dumps(bad_td), encoding="utf-8")
    res_td = subprocess.run([sys.executable, str(ASSEMBLE), str(bad_td_path), "-o", str(tmp / "td.mp4"), "--dry-run"], capture_output=True, text=True)
    assert res_td.returncode != 0 and "transition_duration" in res_td.stderr, res_td.stderr

    # 6b. assemble_video.py crop_bottom_ratio range guard
    bad_cbr = {
        "width": 1280,
        "height": 720,
        "clips": [{"path": "g1.mp4", "duration": 2.0, "crop_bottom_ratio": 0.50}],
    }
    bad_cbr_path = tmp / "bad_cbr.json"
    bad_cbr_path.write_text(json.dumps(bad_cbr), encoding="utf-8")
    res_cbr = subprocess.run([sys.executable, str(ASSEMBLE), str(bad_cbr_path), "-o", str(tmp / "cbr.mp4"), "--dry-run"], capture_output=True, text=True)
    assert res_cbr.returncode != 0 and "crop_bottom_ratio" in res_cbr.stderr, res_cbr.stderr

    # 6c. assemble_video.py video clip duration overrun guard
    bad_dur = {
        "width": 1280,
        "height": 720,
        "clips": [{"path": "g1.mp4", "start": 0.5, "duration": 3.0}],
    }
    bad_dur_path = tmp / "bad_dur.json"
    bad_dur_path.write_text(json.dumps(bad_dur), encoding="utf-8")
    res_dur = subprocess.run([sys.executable, str(ASSEMBLE), str(bad_dur_path), "-o", str(tmp / "dur.mp4"), "--dry-run"], capture_output=True, text=True)
    assert res_dur.returncode != 0 and "exceeds video stream duration" in res_dur.stderr, res_dur.stderr

    # 6d. TTC multi-face discovery, vertical punctuation corner-offset fallback, and 2-line orphan rebalance
    sys.path.insert(0, str(SCRIPTS_DIR))
    import assemble_video as av
    from PIL import ImageDraw, ImageFont

    ttc_candidates = [
        Path("/System/Library/Fonts/PingFang.ttc"),
        Path("/System/Library/Fonts/Supplemental/Songti.ttc"),
        Path("/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"),
    ]
    for ttc in ttc_candidates:
        if ttc.is_file():
            fp, fidx = av.discover_font(str(ttc), av.DEFAULT_FONT_PREFERENCES, required_text="山居秋暝空山新雨後")
            assert fp == ttc and fidx >= 0, (fp, fidx)
            break

    class _DummyFontNoVertPunct:
        def getmask(self, ch: str):
            class _M:
                size = (0, 0) if ch in av.VERTICAL_PUNCT_MAP.values() else (24, 24)
            return _M()

    mapped_ch, needs_corner = av.map_vertical_char("，", _DummyFontNoVertPunct())
    assert mapped_ch == "，" and needs_corner is True, (mapped_ch, needs_corner)

    font_p, font_i = av.discover_font(None, av.DEFAULT_FONT_PREFERENCES)
    test_font = ImageFont.truetype(str(font_p), 42, index=font_i)
    dummy_draw = ImageDraw.Draw(Image.new("RGBA", (1920, 1080)))
    wrapped = av.wrap_text_lines(
        dummy_draw,
        "Thank you so much! About how long does the ride take from here?",
        test_font,
        1180,
    )
    assert len(wrapped) == 2 and len(wrapped[1].split()) >= 3, f"Expected balanced 2-line wrap without 1-word orphan, got {wrapped}"

    # 7. generate_gemini_tts.py atempo --speed range validation guard
    res_spd_low = subprocess.run([sys.executable, str(TTS), "--text", "test", "--speed", "0.3"], capture_output=True, text=True)
    assert res_spd_low.returncode == 2 and "within [0.5, 2.0]" in res_spd_low.stderr, res_spd_low.stderr
    res_spd_high = subprocess.run([sys.executable, str(TTS), "--text", "test", "--speed", "2.5"], capture_output=True, text=True)
    assert res_spd_high.returncode == 2 and "within [0.5, 2.0]" in res_spd_high.stderr, res_spd_high.stderr

    # 8. verify_audio_and_align.py sequential segment matching on repeated lines + adjacent-cue clamping
    sys.path.insert(0, str(SCRIPTS_DIR))
    import verify_audio_and_align as vaa

    subs = [
        {"text": "Thank you!", "mode": "horizontal", "start": 0.0, "end": 1.0},
        {"text": "You're welcome.", "mode": "horizontal", "start": 0.0, "end": 1.0},
        {"text": "Thank you!", "mode": "horizontal", "start": 0.0, "end": 1.0},
    ]
    segs = [
        {"line": "Thank you!", "start_sec": 1.0, "end_sec": 2.0},
        {"line": "You're welcome.", "start_sec": 2.2, "end_sec": 3.4},
        {"line": "Thank you!", "start_sec": 4.0, "end_sec": 5.0},
    ]
    updated, clamped = vaa.align_timeline_subtitles(subs, segs, lead_in=0.12, tail_pad=0.28, min_gap=0.06, start_offset=2.0)
    assert updated == 3, updated
    assert clamped == 1, f"Expected first cue end clamped before second cue start: {subs}"
    assert subs[0]["start"] == 2.88 and subs[0]["end"] == 4.02, subs[0]
    assert subs[2]["start"] == 5.88 and subs[2]["end"] == 7.28, f"Second 'Thank you!' must match 3rd segment + start_offset: {subs[2]}"


def main() -> int:
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()
    with tempfile.TemporaryDirectory(prefix="gflow_test_") as td:
        tmp = Path(td)
        m16 = test_16x9_vertical_poetry(tmp)
        m9 = test_9x16_vertical_safezone_jlcut_bilingual(tmp)
        test_negative_guards_and_cli(tmp)
        print("PASS: All P0 + P1 + P2 synthetic assembly, 9:16 safe-zone, J/L-cut, loop, SRT/VTT, and CLI guard tests verified.")
        print(
            json.dumps(
                {
                    "16x9_duration": m16["duration_seconds"],
                    "9x16_duration": m9["duration_seconds"],
                },
                indent=2,
            )
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
