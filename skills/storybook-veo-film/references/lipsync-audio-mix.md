# Native Veo Lip-Sync + Hybrid Audio Mix Reference

This reference documents the exact Python pipeline (`scripts/build_lipsync_mix.py` + `scripts/generate_audio.py`) used in *Knock, Knock — Puhon* to lock Google Flow (Veo) native lip-synced speech, off-camera Edge-TTS lines, foley SFX, and a warm musical underscore into a single master audio track (`master_mix_lipsync.mp3`) and timing manifest (`lipsync_timings.json`).

---

## 1. Extracting Native Veo Lip-Sync Audio Cleanly

Each Veo `*_lip.mp4` clip is ~5–8 seconds long and often starts with 0.5–1.0s of silence before speech begins. Trim that lead-in by passing the **exact same `media_start`** to both `extract_clip_audio()` (Python) and `data-media-start="..."` (HyperFrames `<video>` tag).

```python
import os, subprocess
from generate_audio import read_wav_stereo

def extract_clip_audio(ffmpeg_path, mp4_path, media_start, dur, gain=2.2):
    tmp_wav = mp4_path + ".seg.wav"
    subprocess.check_call(
        [
            ffmpeg_path, "-y",
            "-ss", f"{media_start:.3f}",
            "-t", f"{dur:.3f}",
            "-i", mp4_path,
            "-vn", "-ar", "44100", "-ac", "2",
            tmp_wav,
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    samples = read_wav_stereo(tmp_wav)
    os.remove(tmp_wav)

    # Soft-normalize peak to ~0.80 and apply 70ms linear edge fades to prevent clicks
    peak = max((max(abs(l), abs(r)) for l, r in samples), default=0.1)
    scale = min(gain, 0.80 / max(peak, 0.05))
    sr = 44100
    fade_n = int(0.07 * sr)
    n = len(samples)
    for i in range(n):
        f = 1.0
        if i < fade_n:
            f = i / fade_n
        elif i > n - fade_n:
            f = max(0.0, (n - i) / fade_n)
        g = scale * f
        samples[i][0] = max(-0.95, min(0.95, samples[i][0] * g))
        samples[i][1] = max(-0.95, min(0.95, samples[i][1] * g))
    return samples
```

---

## 2. Detecting Exact Speech Envelope Windows (For Millisecond Captions)

Run a quick 50ms RMS energy scan over each extracted WAV segment to find exact speech onset/offset timestamps relative to `media_start`, then add the scene's timeline `t_start` to get the exact caption `start` and `end`:

```python
import math

def detect_speech_windows(samples, sr=44100, win_ms=50, thresh=0.035, min_gap_s=0.35):
    step = int(sr * win_ms / 1000)
    active = []
    for i in range(0, len(samples), step):
        chunk = samples[i:i + step]
        if not chunk:
            break
        rms = math.sqrt(sum((l*l + r*r) * 0.5 for l, r in chunk) / len(chunk))
        if rms >= thresh:
            t0 = i / sr
            t1 = (i + len(chunk)) / sr
            if active and t0 - active[-1][1] <= min_gap_s:
                active[-1][1] = t1
            else:
                active.append([round(t0, 2), round(t1, 2)])
    return active
```

---

## 3. Mixing Off-Camera TTS, Native Lip-Sync, Foley & Score

1. **Keep music bed ducked** (`~0.30` gain) under all dialogue, swelling gently at `climax_t` (the door opening / reveal) and resolving softly under the 4.5s brand outro.
2. **Pre-mix everything in Python** into a single clamped stereo buffer (`[-0.96, 0.96]`) → write temp WAV → encode `assets/audio/master_mix_lipsync.mp3` at `192k`.
   - Why pre-mix in Python? It avoids stripped FFmpeg builds that lack `afade`/`silenceremove`, eliminates multi-track drift in headless Chrome, and guarantees deterministic renders across machines.
3. **Output `assets/audio/lipsync_timings.json`** with:
   - `totalDuration`, `storyEnd`, `climaxStart`, `outroStart`
   - `scenes[]`: `{ id, src, start, dur, mediaStart }`
   - `captions[]`: `{ text, speaker, start, end }`
