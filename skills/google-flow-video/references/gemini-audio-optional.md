# Optional Google AI Studio Audio (Gemini TTS Single/Multi-Speaker & Lyria BGM)

Use this reference when the user wants Google AI Studio / Gemini API for **expressive speech synthesis (single-speaker or multi-speaker dialogue TTS)** with tone/pacing/emotion controls, and/or **instrumental background music (Lyria)** alongside Google Flow visuals. This companion is opt-in and never required for visual-only or Flow-native-sound projects.

## Guided API Key Setup (Google AI Studio)

1. Open [Google AI Studio API Keys](https://aistudio.google.com/apikey) and create an API key.
2. Store it locally—**never** commit it to Git or paste it into skill files:
   ```bash
   mkdir -p ~/.config/google-flow
   chmod 700 ~/.config/google-flow
   printf 'GEMINI_API_KEY="YOUR_KEY_HERE"\n' > ~/.config/google-flow/.env
   chmod 600 ~/.config/google-flow/.env
   ```
3. Verify without printing the key:
   ```bash
   test -n "$GEMINI_API_KEY" || test -f ~/.config/google-flow/.env
   ```

## Gemini TTS (Single-Speaker & Multi-Speaker Dialogue)

Aligned with the official `google-genai` SDK (`>=2.33.0`):

- **Models**:
  - `gemini-2.5-flash-preview-tts` (fast baseline for STEM, micro-lessons, and bilingual dialogue).
  - `gemini-2.5-pro-preview-tts` (higher prosodic expressiveness for classical poetry and documentary narration).
  - `gemini-3.8-flash-tts` (via `interactions.create` with `speech_metadata.style` annotations).
- **30 Official Prebuilt Voices** (`--list-voices`):
  - `Charon`: calm, steady, deep male baseline (classical poetry & `history-doc`).
  - `Kore`: firm, clear, articulate female baseline (`stem-explainer` & dialogue partner).
  - `Aoede`: warm, gentle female baseline (`howto-lab-demo` & lyrical poetry).
  - `Puck`: upbeat, energetic male baseline (`micro-lesson-vertical` & conversational student).
  - `Fenrir`: dramatic, lower-middle male baseline (epic/heroic verse).

### Single-Speaker Narration
```bash
uv run --with "google-genai>=2.33.0" python3 scripts/generate_gemini_tts.py \
  --text "當白光穿過三稜鏡時，不同波長的色光折射角不同，便分散成七彩光譜。" \
  --model gemini-2.5-flash-preview-tts \
  --voice Kore \
  --tone "清晰、理性、富有好奇心與教學引導感" \
  --pacing "中速穩健，關鍵科學名詞前後微停頓" \
  --emotion "探索自然規律的專注與明朗" \
  --language "Traditional Chinese (Taiwan Mandarin)" \
  -o narration.wav
```

### Multi-Speaker Dialogue (`language-dialogue` Preset)
`scripts/generate_gemini_tts.py` supports both:
1. **Native 2-speaker `MultiSpeakerVoiceConfig`** (`--speakers "Alex=Puck,Lin=Kore" --multi-mode native`), and
2. **Deterministic per-turn stitched dialogue** (`--multi-mode stitch` or `--dialogue-json turns.json --out-meta turns_meta.json`) supporting 2+ speakers, custom inter-turn pauses (`--turn-pause 0.45`), and exact sample-counted turn timestamps:

```bash
uv run --with "google-genai>=2.33.0" python3 scripts/generate_gemini_tts.py \
  --speakers "Alex=Puck,Lin=Kore" \
  --multi-mode native \
  --language "Bilingual English and Traditional Chinese (Taiwan Mandarin)" \
  --tone "自然生活化、咬字清楚、友善互動" \
  --text $'Alex: Excuse me, how do I get to Taipei 101 from here?\nLin: Take the Red Line MRT toward Xiangshan and get off at Taipei 101 Station.' \
  -o dialogue.wav
```

### Mandatory Audio QA & Auto-Alignment Gate (`scripts/verify_audio_and_align.py`)
Never guess subtitle timestamps by hand. Always run:
```bash
uv run --with "google-genai>=2.33.0" python3 scripts/verify_audio_and_align.py \
  --genre language-dialogue \
  --audio dialogue.wav \
  --lines \
    "Excuse me, how do I get to Taipei 101 from here?" \
    "Take the Red Line MRT toward Xiangshan and get off at Taipei 101 Station." \
  --update-timeline timeline.json \
  --out-json narration_qa.json
```
- Fails loudly (`exit code 3`) if `accuracy_pass` is `false`.
- Automatically matches `sub["spoken_text"]` or `sub["text"]` in `timeline.json` and enforces **adjacent-cue clamping** (`--min-gap 0.06`) so sequential horizontal captions never overlap.
- **Honest limit**: Multimodal audio QA catches omissions, extra words, and timing drift, while subtle Mandarin tone nuances still require human listening acceptance ([production-handoff.md](production-handoff.md)).

## Gemini Lyria Music Generation (BGM)

```bash
uv run --with "google-genai>=2.33.0" python3 scripts/generate_gemini_bgm.py \
  --prompt "Purely instrumental minimal ambient electronic marimba and soft felt piano, curious scientific discovery mood, 92 BPM, no vocals, no lyrics" \
  --image storyboard/shot_01.jpg \
  --model lyria-3-clip-preview \
  -o bgm.mp3
```
- Outputs 44.1 kHz stereo MP3 with embedded **SynthID** watermark and reports probed `duration_sec` in JSON stdout.
- When `timeline.json` total runtime exceeds `bgm.mp3` duration (e.g. a 40–60 s lesson with a 30 s `lyria-3-clip-preview` track), `scripts/assemble_video.py` **automatically loops and crossfades** the BGM (`bgm.loop: true`, `bgm.loop_crossfade: 1.2`) so music never cuts out early.

## Loudness & Mix Handoff to `scripts/assemble_video.py`

- **Three-track sidechain ducking**: `narration.volume: 1.18`, `bgm.volume: 0.30` with `sidechaincompress`, Flow clip `ambience_volume: 0.25–0.30`.
- **EBU R128 loudness normalization** (`loudness.enabled: true` by default): targets **`-16.0 LUFS`** (`TP -1.5 dBTP`) for `16:9` web/classroom films and **`-14.0 LUFS`** for `9:16` mobile micro-lessons, followed by `48 kHz` resampling and master `alimiter=limit=0.95`.
