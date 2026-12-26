# Educational Video Genre Presets (6 Core Formats)

Use this reference alongside `scripts/genre_presets.py`, `scripts/plan_edu_storyboard.py`, and `scripts/compile_flow_prompts.py --genre <id>` to select the appropriate framing, aspect ratio, Flow generation mode, subtitle readability backdrop, loudness target, and QA rubric.

Inspect all presets from the terminal:

```bash
python3 scripts/genre_presets.py --list
python3 scripts/genre_presets.py --show micro-lesson-vertical
```

## Preset Matrix

| Genre ID | Format & Aspect | Recommended Flow Mode & Model | Subtitle Layout & Backdrop | Audio & Loudness | Primary QA Gate Focus |
| --- | --- | --- | --- | --- | --- |
| `stem-explainer` | `16:9` (`1920×1080`) | `i2v` single start-frame, or `start_end_frames` (`-i` + `-e`) for same-camera optical/state transitions (`veo-lite`) | Horizontal lower-third, `pill` backdrop, bilingual scientific terms | Single instructor (`Kore`), minimal marimba/synth Lyria BGM, `-16 LUFS` | Scientific & physical plausibility, apparatus state continuity, zero garbled AI formulas/text |
| `history-doc` | `16:9` (`1920×1080`) | `i2v` single start-frame (`veo-lite`) + shimmer-free oversampled archival diagram/title cards (`push_in` / `gentle_push`) | Horizontal lower-third, `scrim` gradient or `pill`, chapter `title_card` | Authoritative narrator (`Charon`), cello/acoustic historical BGM, J-cut ambience (`audio_offset < 0`), `-16 LUFS` | Era authenticity (architecture, wardrobe, tools, light sources), zero modern anachronisms |
| `language-dialogue` | `16:9` (`1920×1080`) | `r2v` (`--ref` ingredients and/or Flow `@Character` entities) or character-locked `i2i` → `i2v` (`veo-lite`) | Horizontal stacked **bilingual** (`text` + `secondary_text`) + `speaker` badge on `pill` backdrop | **Multi-speaker Gemini TTS** (`--speakers "Alex=Puck,Lin=Kore"`), subtle acoustic cafe BGM, `-16 LUFS` | Dual-character identity persistence, 180-degree conversational eyeline logic, turn-by-turn lip/gesture plausibility |
| `micro-lesson-vertical` | **`9:16` (`1080×1920`)** | `i2v` with `omni-1.2-flash` variable `--duration 4..6` (or trimmed `veo-lite --aspect 9:16`) | Horizontal auto-wrapped `pill` + `stroke` inside **`vertical_9_16` safe zones** (top ≥12%, bottom ≥22%, right ≥14% clear) | Energetic presenter (`Puck`), upbeat lo-fi educational BGM, **`-14 LUFS`** mobile target | True 9:16 vertical composition, upper-middle subject placement, mobile UI chrome clearance |
| `howto-lab-demo` | `16:9` (`1920×1080`) | `i2v` single start-frame (`veo-lite`) from 45-degree workbench / overhead / macro stills | Horizontal lower-third `pill` with step badge (`speaker: "Step 1"`), L-cut tool foley (`audio_offset > 0`) | Calm lab instructor (`Aoede`), pizzicato/kalimba BGM, `-16 LUFS` | Workbench & tool permanence across steps, anatomically plausible two-hand instrument grip, lab safety |
| `classical-poetry` | `16:9` (`1920×1080`) | Mandatory Stage 1.5 vernacular dramaturgy (`translate_classical_brief.py`) → `i2v` single start-frame (`veo-lite`) | Right-to-left **`vertical`** `Noto Serif TC` Bold with Unicode vertical CJK punctuation (`︽︾﹁﹂︱`) in alternating left/right negative space | Expressive recitation (`gemini-2.5-pro-preview-tts`, `Charon`/`Fenrir`/`Aoede`), guqin/xiao Lyria BGM, `-16 LUFS` | Literal time-of-day & weather fidelity to unpacked classical meaning, de-staged natural cinema motion |

## End-to-End Genre Command Sequence

1. **Plan genre storyboard & cross-shot continuity ledger**:
   - For modern educational genres (`stem-explainer`, `history-doc`, `language-dialogue`, `micro-lesson-vertical`, `howto-lab-demo`):
     ```bash
     uv run --with "google-genai>=2.33.0" python3 scripts/plan_edu_storyboard.py \
       --genre stem-explainer \
       --title "光的折射與彩虹成因" \
       --subtitle "國中自然科學・光學單元" \
       --text-file script.txt \
       --shots 3 \
       -o dramaturgy_plan.json
     ```
   - For Classical Chinese poetry or prose (`classical-poetry`):
     ```bash
     uv run --with "google-genai>=2.33.0" python3 scripts/translate_classical_brief.py \
       --title "山居秋暝" \
       --author "唐・王維" \
       --text "空山新雨後，天氣晚來秋。明月松間照，清泉石上流。" \
       --shots 4 \
       -o dramaturgy_plan.json
     ```
2. **Compile official Google Flow / Veo 3.1 / Omni prompts**:
   ```bash
   uv run --with "google-genai>=2.33.0" python3 scripts/compile_flow_prompts.py \
     dramaturgy_plan.json \
     --genre stem-explainer \
     --max-credits 10 \
     -o compiled_flow_prompts.json
   ```
3. **Verify stills (`verify_storyboard_semantics.py`), generate Flow clips, verify moving keyframes (`verify_video_clips.py`), verify/align audio (`verify_audio_and_align.py`), and render (`assemble_video.py --export-srt out.srt --export-vtt out.vtt`)**.
