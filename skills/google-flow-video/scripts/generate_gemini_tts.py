#!/usr/bin/env python3
"""Generate single-speaker or multi-speaker narration via Google AI Studio / Gemini TTS API.

Aligns with official google-genai SDK (>=2.33.0):
- Single-speaker: gemini-2.5-flash-preview-tts / gemini-2.5-pro-preview-tts via models.generate_content
  (response_modalities=["AUDIO"], SpeechConfig + PrebuiltVoiceConfig, director style prompt)
- Multi-speaker (2 speakers native): SpeechConfig + MultiSpeakerVoiceConfig + SpeakerVoiceConfig
- Multi-speaker stitched (2+ speakers or exact per-turn pause/timing control): turn-by-turn synthesis
  with clean PCM silence padding and deterministic per-turn timestamp metadata
- gemini-3.8-flash-tts via interactions.create (speech_metadata style annotation)
"""
from __future__ import annotations

import argparse
import base64
import json
import os
import re
import shutil
import subprocess
import sys
import wave
from pathlib import Path
from typing import Any


PREBUILT_VOICES = [
    "Zephyr", "Puck", "Charon", "Kore", "Fenrir", "Leda", "Orus", "Aoede",
    "Callirrhoe", "Autonoe", "Enceladus", "Iapetus", "Umbriel", "Algieba",
    "Despina", "Erinome", "Algenib", "Rasalgethi", "Laomedeia", "Achernar",
    "Alnilam", "Schedar", "Gacrux", "Pulcherrima", "Achird", "Zubenelgenubi",
    "Vindemiatrix", "Sadachbia", "Sadaltager", "Sulafat",
]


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


def build_style_instruction(tone: str, pacing: str, emotion: str, language: str, extra: str) -> str:
    parts = []
    if language:
        parts.append(f"Language/Accent: {language}")
    if tone:
        parts.append(f"Tone/Style: {tone}")
    if emotion:
        parts.append(f"Emotion: {emotion}")
    if pacing:
        parts.append(f"Pacing/Pauses: {pacing}")
    if extra:
        parts.append(f"Additional direction: {extra}")
    return "; ".join(parts)


def parse_speakers_spec(spec: str) -> dict[str, str]:
    """Parse 'Alex=Puck,Lin=Kore' into {'Alex': 'Puck', 'Lin': 'Kore'}."""
    mapping: dict[str, str] = {}
    for item in spec.split(","):
        item = item.strip()
        if not item:
            continue
        if "=" not in item:
            raise ValueError(f"Invalid --speakers entry '{item}'. Expected 'SpeakerName=VoiceName'.")
        spk, voice = item.split("=", 1)
        spk = spk.strip()
        voice = voice.strip()
        if not spk or not voice:
            raise ValueError(f"Invalid --speakers entry '{item}'.")
        mapping[spk] = voice
    return mapping


def parse_dialogue_turns(text: str, speaker_map: dict[str, str], default_pause: float) -> list[dict[str, Any]]:
    turns: list[dict[str, Any]] = []
    pattern = re.compile(r"^\s*([^:：]+)\s*[:：]\s*(.+?)\s*$")
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        m = pattern.match(line)
        if m and m.group(1).strip() in speaker_map:
            spk = m.group(1).strip()
            utterance = m.group(2).strip()
            turns.append(
                {
                    "speaker": spk,
                    "voice": speaker_map[spk],
                    "text": utterance,
                    "pause_after_sec": default_pause,
                }
            )
        elif turns:
            turns[-1]["text"] += " " + line
        else:
            first_spk = next(iter(speaker_map.keys()))
            turns.append(
                {
                    "speaker": first_spk,
                    "voice": speaker_map[first_spk],
                    "text": line,
                    "pause_after_sec": default_pause,
                }
            )
    return turns


def decode_pcm_from_response(raw: bytes, mime_type: str) -> tuple[bytes, int]:
    mime = (mime_type or "").lower()
    sample_rate = 24000
    if "rate=" in mime:
        try:
            sample_rate = int(mime.split("rate=")[1].split(";")[0].strip())
        except ValueError:
            pass
    if raw.startswith(b"RIFF"):
        import io
        with wave.open(io.BytesIO(raw), "rb") as wf:
            return wf.readframes(wf.getnframes()), wf.getframerate()
    return raw, sample_rate


def save_audio_bytes(raw: bytes, mime_type: str, out_path: Path) -> Path:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    mime = (mime_type or "").lower()
    if "pcm" in mime or "l16" in mime or (not raw.startswith(b"RIFF") and not raw.startswith(b"ID3") and not raw.startswith(b"\xff\xfb")):
        pcm, sample_rate = decode_pcm_from_response(raw, mime_type)
        wav_path = out_path if out_path.suffix.lower() == ".wav" else out_path.with_suffix(".wav")
        with wave.open(str(wav_path), "wb") as wf:
            wf.setnchannels(1)
            wf.setsampwidth(2)
            wf.setframerate(sample_rate)
            wf.writeframes(pcm)
        return wav_path
    out_path.write_bytes(raw)
    return out_path


def probe_duration_sec(path: Path) -> float:
    if path.suffix.lower() == ".wav":
        try:
            with wave.open(str(path), "rb") as wf:
                return round(wf.getnframes() / float(wf.getframerate() or 24000), 3)
        except wave.Error:
            pass
    ffprobe = shutil.which("ffprobe")
    if ffprobe:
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
                pass
    return 0.0


def validate_atempo_speed(speed: float) -> None:
    if not (0.5 <= speed <= 2.0):
        raise ValueError(
            f"--speed must be within [0.5, 2.0] for clean FFmpeg atempo speech adjustment (got {speed})."
        )


def apply_gentle_tempo(audio_path: Path, speed: float) -> None:
    validate_atempo_speed(speed)
    if abs(speed - 1.0) < 1e-3:
        return
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise RuntimeError("ffmpeg is required for --speed adjustment")
    tmp_path = audio_path.with_name(audio_path.stem + "_tempo" + audio_path.suffix)
    subprocess.run(
        [
            ffmpeg, "-y", "-v", "error", "-i", str(audio_path),
            "-filter:a", f"atempo={speed:.3f}",
            str(tmp_path),
        ],
        check=True,
    )
    tmp_path.replace(audio_path)


def synthesize_single_call(
    client: Any,
    types_mod: Any,
    model: str,
    text: str,
    voice: str,
    style_dir: str,
) -> tuple[bytes, str]:
    prompt = (
        f"Read the following script aloud faithfully without adding extra commentary.\n"
        f"Delivery direction: {style_dir}\n\n"
        f"Script:\n{text}"
        if style_dir
        else text
    )
    response = client.models.generate_content(
        model=model,
        contents=prompt,
        config=types_mod.GenerateContentConfig(
            response_modalities=["AUDIO"],
            speech_config=types_mod.SpeechConfig(
                voice_config=types_mod.VoiceConfig(
                    prebuilt_voice_config=types_mod.PrebuiltVoiceConfig(voice_name=voice)
                )
            ),
        ),
    )
    if not response.candidates or not response.candidates[0].content or not response.candidates[0].content.parts:
        reason = getattr(response.candidates[0], "finish_reason", "unknown") if response.candidates else "no_candidates"
        raise RuntimeError(f"TTS model {model} returned no audio parts (finish_reason={reason})")
    part = response.candidates[0].content.parts[0]
    inline = part.inline_data
    raw = inline.data if isinstance(inline.data, bytes) else base64.b64decode(inline.data)
    return raw, getattr(inline, "mime_type", "audio/L16;rate=24000")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--text", type=str, help="Script text to synthesize (single-speaker or 'Speaker: line' multi-speaker)")
    parser.add_argument("--text-file", type=Path, help="UTF-8 file containing script text")
    parser.add_argument(
        "--dialogue-json",
        type=Path,
        default=None,
        help="Optional JSON file containing dialogue turns: [{\"speaker\": \"Alex\", \"voice\": \"Puck\", \"text\": \"...\", \"pause_after_sec\": 0.45}]",
    )
    parser.add_argument("--model", type=str, default="gemini-2.5-flash-preview-tts",
                        help="Gemini TTS model (gemini-2.5-flash-preview-tts, gemini-2.5-pro-preview-tts, gemini-3.8-flash-tts)")
    parser.add_argument("--voice", type=str, default="Charon",
                        help="Prebuilt voice name for single-speaker mode (e.g. Charon, Kore, Aoede, Puck, Fenrir)")
    parser.add_argument(
        "--speakers",
        type=str,
        default="",
        help="Multi-speaker voice mapping, e.g. 'Alex=Puck,Lin=Kore'",
    )
    parser.add_argument(
        "--multi-mode",
        type=str,
        choices=["auto", "native", "stitch"],
        default="auto",
        help="Multi-speaker synthesis strategy: 'native' (2-speaker MultiSpeakerVoiceConfig), 'stitch' (per-turn synthesis with exact timestamps), or 'auto' (native for 2 speakers unless --dialogue-json or --out-meta requests per-turn stitch)",
    )
    parser.add_argument("--turn-pause", type=float, default=0.45,
                        help="Silence pause in seconds inserted between turns in stitch mode (default: 0.45)")
    parser.add_argument("--tone", type=str, default="", help="Voice tone/style descriptor (語氣/風格)")
    parser.add_argument("--pacing", type=str, default="", help="Pacing and pause descriptor (語速/停頓)")
    parser.add_argument("--emotion", type=str, default="", help="Emotional mood descriptor (情緒)")
    parser.add_argument("--language", type=str, default="Traditional Chinese (Taiwan Mandarin)", help="Language/accent guidance")
    parser.add_argument("--extra-direction", type=str, default="", help="Any extra vocal direction")
    parser.add_argument("--speed", type=float, default=1.0, help="Optional gentle ffmpeg atempo multiplier (e.g. 0.92)")
    parser.add_argument("--out-meta", type=Path, default=None, help="Optional JSON path to save synthesis & turn timing metadata")
    parser.add_argument("--env-file", type=Path, default=None, help="Optional .env file containing GEMINI_API_KEY")
    parser.add_argument("--list-voices", action="store_true", help="Print official prebuilt voice names and exit")
    parser.add_argument("--output", "-o", type=Path, default=Path("narration.wav"), help="Output WAV/audio path")
    args = parser.parse_args()

    if args.list_voices:
        print(json.dumps({"voices": PREBUILT_VOICES}, indent=2))
        return 0

    try:
        validate_atempo_speed(args.speed)
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2

    load_dotenv_if_present(args.env_file)
    api_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    if not api_key:
        print(
            "ERROR: GEMINI_API_KEY is not set. Get a key at https://aistudio.google.com/apikey "
            "and export GEMINI_API_KEY=... or place it in ~/.config/google-flow/.env.",
            file=sys.stderr,
        )
        return 2

    speaker_map = parse_speakers_spec(args.speakers) if args.speakers else {}
    dialogue_turns: list[dict[str, Any]] = []
    text = args.text or ""
    if args.text_file:
        text = args.text_file.expanduser().resolve(strict=True).read_text(encoding="utf-8").strip()

    if args.dialogue_json:
        raw_turns = json.loads(args.dialogue_json.expanduser().resolve(strict=True).read_text(encoding="utf-8"))
        turns_list = raw_turns.get("turns", raw_turns) if isinstance(raw_turns, dict) else raw_turns
        for t in turns_list:
            spk = str(t.get("speaker", "Narrator")).strip()
            v = str(t.get("voice") or speaker_map.get(spk) or args.voice).strip()
            speaker_map.setdefault(spk, v)
            dialogue_turns.append(
                {
                    "speaker": spk,
                    "voice": v,
                    "text": str(t["text"]).strip(),
                    "direction": str(t.get("direction", "")).strip(),
                    "pause_after_sec": float(t.get("pause_after_sec", args.turn_pause)),
                }
            )
        if not text:
            text = "\n".join(f"{t['speaker']}: {t['text']}" for t in dialogue_turns)
    elif speaker_map:
        if not text:
            print("ERROR: Provide --text, --text-file, or --dialogue-json.", file=sys.stderr)
            return 2
        dialogue_turns = parse_dialogue_turns(text, speaker_map, args.turn_pause)
    elif not text:
        print("ERROR: Provide --text, --text-file, or --dialogue-json.", file=sys.stderr)
        return 2

    style_dir = build_style_instruction(args.tone, args.pacing, args.emotion, args.language, args.extra_direction)

    from google import genai
    from google.genai import types

    out_path = args.output.expanduser().resolve()
    client = genai.Client(api_key=api_key, http_options={"api_version": "v1beta"})
    turn_segments: list[dict[str, Any]] = []
    mode_used = "single"

    if speaker_map:
        choose_native = (
            args.multi_mode == "native"
            or (args.multi_mode == "auto" and len(speaker_map) == 2 and not args.dialogue_json)
        )
        if args.multi_mode == "native" and len(speaker_map) != 2:
            print(
                f"ERROR: Gemini native MultiSpeakerVoiceConfig requires exactly 2 distinct speakers (got {len(speaker_map)}). "
                "Use --multi-mode stitch for 3+ speakers.",
                file=sys.stderr,
            )
            return 2

        if choose_native:
            mode_used = "multi_speaker_native"
            prompt = (
                f"TTS the following conversation between {' and '.join(speaker_map.keys())} faithfully without adding extra commentary.\n"
                f"Delivery direction: {style_dir}\n\n"
                f"{text}"
                if style_dir
                else f"TTS the following conversation:\n{text}"
            )
            speaker_cfgs = [
                types.SpeakerVoiceConfig(
                    speaker=spk,
                    voice_config=types.VoiceConfig(
                        prebuilt_voice_config=types.PrebuiltVoiceConfig(voice_name=v_name)
                    ),
                )
                for spk, v_name in speaker_map.items()
            ]
            response = client.models.generate_content(
                model=args.model,
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_modalities=["AUDIO"],
                    speech_config=types.SpeechConfig(
                        multi_speaker_voice_config=types.MultiSpeakerVoiceConfig(
                            speaker_voice_configs=speaker_cfgs
                        )
                    ),
                ),
            )
            if not response.candidates or not response.candidates[0].content or not response.candidates[0].content.parts:
                reason = getattr(response.candidates[0], "finish_reason", "unknown") if response.candidates else "no_candidates"
                raise RuntimeError(f"Multi-speaker TTS {args.model} returned no audio parts (finish_reason={reason})")
            part = response.candidates[0].content.parts[0]
            inline = part.inline_data
            raw = inline.data if isinstance(inline.data, bytes) else base64.b64decode(inline.data)
            saved = save_audio_bytes(raw, getattr(inline, "mime_type", "audio/L16;rate=24000"), out_path)
        else:
            mode_used = "multi_speaker_stitch"
            pcm_chunks: list[bytes] = []
            sample_rate = 24000
            cursor = 0.0
            lead_in_sec = 0.15
            lead_bytes = b"\x00\x00" * int(sample_rate * lead_in_sec)
            pcm_chunks.append(lead_bytes)
            cursor += lead_in_sec

            for idx, turn in enumerate(dialogue_turns):
                t_dir = turn.get("direction") or style_dir
                raw, mime = synthesize_single_call(
                    client, types, args.model, turn["text"], turn["voice"], t_dir
                )
                pcm, sr = decode_pcm_from_response(raw, mime)
                if idx == 0:
                    sample_rate = sr
                dur = len(pcm) / float(2 * sample_rate)
                start_sec = round(cursor, 3)
                end_sec = round(cursor + dur, 3)
                turn_segments.append(
                    {
                        "index": idx + 1,
                        "speaker": turn["speaker"],
                        "voice": turn["voice"],
                        "text": turn["text"],
                        "start_sec": start_sec,
                        "end_sec": end_sec,
                    }
                )
                pcm_chunks.append(pcm)
                cursor += dur
                pause_after = float(turn.get("pause_after_sec", args.turn_pause))
                if pause_after > 0:
                    pcm_chunks.append(b"\x00\x00" * int(sample_rate * pause_after))
                    cursor += pause_after

            wav_path = out_path if out_path.suffix.lower() == ".wav" else out_path.with_suffix(".wav")
            wav_path.parent.mkdir(parents=True, exist_ok=True)
            with wave.open(str(wav_path), "wb") as wf:
                wf.setnchannels(1)
                wf.setsampwidth(2)
                wf.setframerate(sample_rate)
                wf.writeframes(b"".join(pcm_chunks))
            saved = wav_path
    elif "3.8" in args.model or "interactions" in args.model:
        mode_used = "interactions_single"
        interaction = client.interactions.create(
            model=args.model,
            input=[
                {
                    "type": "user_input",
                    "content": [
                        {
                            "type": "text",
                            "text": text,
                            "annotations": [
                                {
                                    "type": "speech_metadata",
                                    "style": style_dir or "natural, expressive, clear",
                                }
                            ],
                        }
                    ],
                }
            ],
            response_format={"type": "audio"},
            generation_config={"speech_config": [{"voice": args.voice}]},
        )
        audio_bytes = None
        mime_type = "audio/wav"
        for step in getattr(interaction, "steps", []) or []:
            if getattr(step, "type", "") == "model_output":
                for item in getattr(step, "content", []) or []:
                    if getattr(item, "type", "") == "audio":
                        audio_bytes = base64.b64decode(item.data)
                        mime_type = getattr(item, "mime_type", mime_type)
                        break
        if not audio_bytes:
            raise RuntimeError("No audio returned by interactions API")
        saved = save_audio_bytes(audio_bytes, mime_type, out_path)
    else:
        raw, mime = synthesize_single_call(client, types, args.model, text, args.voice, style_dir)
        saved = save_audio_bytes(raw, mime, out_path)

    apply_gentle_tempo(saved, args.speed)
    if abs(args.speed - 1.0) >= 1e-3 and turn_segments:
        for seg in turn_segments:
            seg["start_sec"] = round(seg["start_sec"] / args.speed, 3)
            seg["end_sec"] = round(seg["end_sec"] / args.speed, 3)

    duration_sec = probe_duration_sec(saved)
    result_payload: dict[str, Any] = {
        "status": "ok",
        "output": str(saved),
        "duration_sec": duration_sec,
        "mode": mode_used,
        "model": args.model,
        "voice": speaker_map if speaker_map else args.voice,
        "direction": style_dir,
        "speed": args.speed,
    }
    if turn_segments:
        result_payload["segments"] = turn_segments
    if args.out_meta:
        meta_path = args.out_meta.expanduser().resolve()
        meta_path.parent.mkdir(parents=True, exist_ok=True)
        meta_path.write_text(json.dumps(result_payload, ensure_ascii=False, indent=2), encoding="utf-8")

    print(json.dumps(result_payload, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
