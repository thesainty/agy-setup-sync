#!/usr/bin/env python3
"""Canonical educational video genre presets for the Google Flow Skill pipeline.

Provides aspect ratios, subtitle layout/backdrop defaults, loudness targets,
recommended Gemini TTS voice defaults, camera/shot-scale rhythms, and
multimodal QA rubrics for 6 core educational video genres plus 'general'.
"""
from __future__ import annotations

import argparse
import json
import sys
from typing import Any


GENRE_PRESETS: dict[str, dict[str, Any]] = {
    "stem-explainer": {
        "id": "stem-explainer",
        "display_name": "STEM Explainer (科學原理圖解)",
        "aspect": "16:9",
        "width": 1920,
        "height": 1080,
        "fps": 24,
        "subtitle_mode": "horizontal",
        "subtitle_backdrop": "pill",
        "bilingual_recommended": True,
        "safe_zone": "landscape_16_9",
        "negative_space_guidance": (
            "Keep the bottom 20% lower-third calm and uncluttered for horizontal scientific captions; "
            "center physical phenomena, optical paths, or apparatus cleanly in the upper two-thirds. "
            "Never render garbled AI text or formulas inside the raw image."
        ),
        "shot_rhythm": ["title_card", "macro", "medium", "close-up", "wide"],
        "default_flow_model": "veo-lite",
        "default_flow_mode": "i2v",
        "recommended_transitions": ["cut", "dissolve", "fadeblack"],
        "tts": {
            "voice": "Kore",
            "tone": "清晰、理性、富有好奇心與教學引導感",
            "pacing": "中速穩健，關鍵科學名詞前後微停頓 0.4 秒",
            "emotion": "探索自然規律的專注與明朗",
        },
        "bgm_prompt": (
            "Purely instrumental minimal ambient electronic marimba, soft felt piano, and warm synth pulse, "
            "curious scientific discovery mood, 92 BPM, clean mix, no vocals, no lyrics"
        ),
        "loudness": {"enabled": True, "target_i": -16.0, "true_peak": -1.5, "lra": 11.0},
        "qa_rubric": (
            "Verify physical and scientific plausibility of the depicted apparatus or natural phenomenon, "
            "consistent lighting/materials across state changes, zero garbled AI text/equations in the frame, "
            "and uncluttered lower-third space for captions."
        ),
    },
    "history-doc": {
        "id": "history-doc",
        "display_name": "History & Humanities Documentary (歷史人文紀錄短片)",
        "aspect": "16:9",
        "width": 1920,
        "height": 1080,
        "fps": 24,
        "subtitle_mode": "horizontal",
        "subtitle_backdrop": "scrim",
        "bilingual_recommended": False,
        "safe_zone": "landscape_16_9",
        "negative_space_guidance": (
            "Compose widescreen documentary frames on 35mm cinema optics with natural chiaroscuro lighting "
            "and an uncluttered lower-third band for documentary narration subtitles. Zero modern anachronisms, "
            "zero AI-rendered signage or text."
        ),
        "shot_rhythm": ["title_card", "still_motion", "close-up", "medium", "wide"],
        "default_flow_model": "veo-lite",
        "default_flow_mode": "i2v",
        "recommended_transitions": ["fadeblack", "dissolve", "cut"],
        "tts": {
            "voice": "Charon",
            "tone": "沉穩、厚重、具歷史紀錄片敘事權威感",
            "pacing": "從容穩健，段落之間自然呼吸停頓 0.8 秒",
            "emotion": "對歷史文明與匠人精神的敬意",
        },
        "bgm_prompt": (
            "Purely instrumental historical documentary underscore, warm solo cello, subtle Chinese lute and "
            "low frame drum pulse, contemplative and dignified, 72 BPM, no vocals, no lyrics"
        ),
        "loudness": {"enabled": True, "target_i": -16.0, "true_peak": -1.5, "lra": 11.0},
        "qa_rubric": (
            "Strictly verify historical era authenticity (architecture, tools, wardrobe materials, lighting sources), "
            "absence of modern anachronisms, cross-shot craft/action continuity, and zero garbled text artifacts."
        ),
    },
    "language-dialogue": {
        "id": "language-dialogue",
        "display_name": "Language Dialogue Scene (雙人情境語言對話教學)",
        "aspect": "16:9",
        "width": 1920,
        "height": 1080,
        "fps": 24,
        "subtitle_mode": "horizontal",
        "subtitle_backdrop": "pill",
        "bilingual_recommended": True,
        "safe_zone": "landscape_16_9",
        "negative_space_guidance": (
            "Frame conversational medium and over-the-shoulder shots adhering to the 180-degree eyeline axis, "
            "leaving the bottom 24% clean for stacked bilingual subtitles with speaker badges. "
            "Avoid readable background signs with garbled text."
        ),
        "shot_rhythm": ["wide", "medium", "medium", "two-shot"],
        "default_flow_model": "veo-lite",
        "default_flow_mode": "r2v",
        "recommended_transitions": ["cut", "dissolve"],
        "tts": {
            "multi_speaker": True,
            "speakers": {"Alex": "Puck", "Lin": "Kore"},
            "tone": "自然生活化、發音咬字清楚、友善互動",
            "pacing": "日常對話偏教學清晰語速，輪替之間停頓約 0.5 秒",
            "emotion": "禮貌、親切、自然的真實情境交流",
        },
        "bgm_prompt": (
            "Purely instrumental light acoustic cafe guitar and soft brushed percussion background underscore, "
            "warm everyday urban mood, very subtle and unobtrusive, 88 BPM, no vocals, no lyrics"
        ),
        "loudness": {"enabled": True, "target_i": -16.0, "true_peak": -1.5, "lra": 11.0},
        "qa_rubric": (
            "Verify recurring character identity consistency across cuts (face, hairstyle, clothing), "
            "180-degree conversational eyeline logic (Speaker A looking right <-> Speaker B looking left), "
            "natural listening/speaking gestures, and uncluttered lower-third space for bilingual subtitles."
        ),
    },
    "micro-lesson-vertical": {
        "id": "micro-lesson-vertical",
        "display_name": "9:16 Vertical Micro-Lesson (直式微課短影音)",
        "aspect": "9:16",
        "width": 1080,
        "height": 1920,
        "fps": 24,
        "subtitle_mode": "horizontal",
        "subtitle_backdrop": "pill",
        "bilingual_recommended": False,
        "safe_zone": "vertical_9_16",
        "negative_space_guidance": (
            "Vertical 9:16 mobile framing: place the primary visual subject in the upper-center sweet spot "
            "(between 15% and 62% from the top). Keep the top 12% status-bar zone, bottom 22% platform chrome zone, "
            "and right 14% social-icon rail uncluttered. Zero AI-generated text."
        ),
        "shot_rhythm": ["title_card", "close-up", "macro", "wide"],
        "default_flow_model": "omni-1.2-flash",
        "default_flow_mode": "i2v",
        "default_duration": 5,
        "recommended_transitions": ["cut", "smoothleft", "dissolve"],
        "tts": {
            "voice": "Puck",
            "tone": "充滿活力、節奏明快、吸睛且平易近人的科普短影音風格",
            "pacing": "輕快清晰，重點句微頓強調",
            "emotion": "熱情分享冷知識的驚喜感與親和力",
        },
        "bgm_prompt": (
            "Purely instrumental upbeat modern lo-fi synth pluck and crisp light beat for educational short reel, "
            "bright and engaging, 104 BPM, no vocals, no lyrics"
        ),
        "loudness": {"enabled": True, "target_i": -14.0, "true_peak": -1.5, "lra": 9.0},
        "qa_rubric": (
            "Verify true 9:16 vertical portrait composition, primary subject centered in the upper-middle safe zone "
            "(not clipped by vertical edges or buried in the bottom 22% UI chrome), crisp visual hook, and zero AI text."
        ),
    },
    "howto-lab-demo": {
        "id": "howto-lab-demo",
        "display_name": "How-To & Lab Demonstration (實作實驗／步驟教學示範)",
        "aspect": "16:9",
        "width": 1920,
        "height": 1080,
        "fps": 24,
        "subtitle_mode": "horizontal",
        "subtitle_backdrop": "pill",
        "bilingual_recommended": False,
        "safe_zone": "landscape_16_9",
        "negative_space_guidance": (
            "Use clean 45-degree workbench, overhead tabletop, or macro optical views with crisp task lighting. "
            "Keep the bottom 20% bench edge clean for step-numbered instruction captions. "
            "Ensure proper lab safety and anatomically accurate two-hand tool grip; zero AI text labels."
        ),
        "shot_rhythm": ["title_card", "macro", "close-up", "macro"],
        "default_flow_model": "veo-lite",
        "default_flow_mode": "i2v",
        "recommended_transitions": ["cut", "dissolve"],
        "tts": {
            "voice": "Aoede",
            "tone": "溫和、條理分明、讓人安心跟做的實驗指導語氣",
            "pacing": "步驟清楚、動作關鍵點從容停頓 0.5 秒",
            "emotion": "細膩專注、鼓勵動手觀察",
        },
        "bgm_prompt": (
            "Purely instrumental clean acoustic pizzicato strings, soft kalimba, and gentle warm pad, "
            "focused hands-on classroom laboratory atmosphere, 86 BPM, no vocals, no lyrics"
        ),
        "loudness": {"enabled": True, "target_i": -16.0, "true_peak": -1.5, "lra": 11.0},
        "qa_rubric": (
            "Strictly verify workbench/tool continuity across sequential steps, plausible hand anatomy and grip on "
            "instruments (tweezers, dropper, glass slide, microscope), safe laboratory technique, and causal progression."
        ),
    },
    "classical-poetry": {
        "id": "classical-poetry",
        "display_name": "Classical Poetry & Literary Film (古典詩詞文學意境短片)",
        "aspect": "16:9",
        "width": 1920,
        "height": 1080,
        "fps": 24,
        "subtitle_mode": "vertical",
        "subtitle_backdrop": "stroke",
        "bilingual_recommended": False,
        "safe_zone": "landscape_16_9",
        "negative_space_guidance": (
            "Reserve generous soft-focus negative space on either the left third or right third of the 16:9 frame "
            "(mist, sky, water, dark foliage, or wall shadow) for right-to-left vertical Traditional Chinese calligraphy/serif "
            "columns. De-stage human actions into lived-in natural cinema; never render text inside the still."
        ),
        "shot_rhythm": ["macro", "close-up", "medium", "wide"],
        "default_flow_model": "veo-lite",
        "default_flow_mode": "i2v",
        "recommended_transitions": ["cut", "xfade", "fadeblack"],
        "requires_classical_dramaturgy": True,
        "tts": {
            "voice": "Charon",
            "model": "gemini-2.5-pro-preview-tts",
            "tone": "溫潤、沉靜、富古典詩詞韻律與自然呼吸感",
            "pacing": "緩慢從容，每句詩之間停頓約 1.0 至 1.3 秒",
            "emotion": "空靈澄澈、情景交融的東方詩意",
        },
        "bgm_prompt": (
            "Purely instrumental traditional Chinese guqin and bamboo xiao flute duet, serene mountain autumn "
            "evening after rain, contemplative and airy, 66 BPM, no vocals, no lyrics"
        ),
        "loudness": {"enabled": True, "target_i": -16.0, "true_peak": -1.5, "lra": 12.0},
        "qa_rubric": (
            "Strictly verify time-of-day and weather fidelity to the unpacked vernacular meaning of each poetic line, "
            "historical/cultural authenticity of props and garments, natural unposed motion, and clean left/right negative space."
        ),
    },
    "general": {
        "id": "general",
        "display_name": "General Educational / Short Film",
        "aspect": "16:9",
        "width": 1920,
        "height": 1080,
        "fps": 24,
        "subtitle_mode": "horizontal",
        "subtitle_backdrop": "pill",
        "bilingual_recommended": False,
        "safe_zone": "landscape_16_9",
        "negative_space_guidance": (
            "Maintain an uncluttered lower-third negative-space zone for captions and avoid AI-rendered text."
        ),
        "shot_rhythm": ["close-up", "medium", "wide"],
        "default_flow_model": "veo-lite",
        "default_flow_mode": "i2v",
        "recommended_transitions": ["cut", "dissolve", "fadeblack"],
        "tts": {
            "voice": "Charon",
            "tone": "自然、清晰、具敘事感",
            "pacing": "中速自然停頓",
            "emotion": "穩健專注",
        },
        "bgm_prompt": "Purely instrumental warm cinematic underscore, subtle and supportive, 84 BPM, no vocals, no lyrics",
        "loudness": {"enabled": True, "target_i": -16.0, "true_peak": -1.5, "lra": 11.0},
        "qa_rubric": (
            "Verify visual semantic alignment with the paired script line, cross-shot subject/environment continuity, "
            "and uncluttered caption space with zero garbled text."
        ),
    },
}

CANONICAL_GENRES: tuple[str, ...] = (
    "stem-explainer",
    "history-doc",
    "language-dialogue",
    "micro-lesson-vertical",
    "howto-lab-demo",
    "classical-poetry",
)


def get_genre_preset(genre: str | None) -> dict[str, Any]:
    key = (genre or "general").strip().lower()
    if key not in GENRE_PRESETS:
        valid = ", ".join(sorted(GENRE_PRESETS.keys()))
        raise ValueError(f"Unknown genre '{genre}'. Choose from: {valid}")
    return dict(GENRE_PRESETS[key])


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--list", action="store_true", help="List all canonical educational video genre presets")
    parser.add_argument("--show", type=str, default=None, help="Print full JSON preset for a specific genre ID")
    args = parser.parse_args()

    if args.show:
        try:
            preset = get_genre_preset(args.show)
        except ValueError as exc:
            print(json.dumps({"status": "error", "detail": str(exc)}, ensure_ascii=False), file=sys.stderr)
            return 2
        print(json.dumps(preset, ensure_ascii=False, indent=2))
        return 0

    summary = [
        {
            "id": gid,
            "display_name": GENRE_PRESETS[gid]["display_name"],
            "aspect": GENRE_PRESETS[gid]["aspect"],
            "resolution": f"{GENRE_PRESETS[gid]['width']}x{GENRE_PRESETS[gid]['height']}",
            "subtitle_mode": GENRE_PRESETS[gid]["subtitle_mode"],
            "subtitle_backdrop": GENRE_PRESETS[gid]["subtitle_backdrop"],
            "default_flow_model": GENRE_PRESETS[gid]["default_flow_model"],
            "default_flow_mode": GENRE_PRESETS[gid]["default_flow_mode"],
        }
        for gid in CANONICAL_GENRES
    ]
    print(json.dumps({"genres": summary}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
