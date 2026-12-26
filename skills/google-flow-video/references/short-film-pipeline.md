# End-to-End Educational & Narrative Short-Film Pipeline

Use this reference when producing a multi-shot educational explainer, documentary, bilingual dialogue scene, `9:16` vertical micro-lesson, hands-on lab demo, or classical poetry film across a local agent (Antigravity, Codex, or Claude Code), Google Flow, and deterministic FFmpeg assembly (`scripts/assemble_video.py`).

## Stage 0 — Select Genre Preset ([genre-presets.md](genre-presets.md))

Pick the closest preset from `scripts/genre_presets.py --list` (`stem-explainer`, `history-doc`, `language-dialogue`, `micro-lesson-vertical`, `howto-lab-demo`, or `classical-poetry`) to lock aspect ratio (`16:9` vs `9:16`), subtitle layout (`horizontal` vs `vertical`), readability backdrop (`pill`, `scrim`, `stroke`), loudness target (`-16` vs `-14 LUFS`), and QA rubric.

## Stage 0.5 — Brief Deconstruction & Script Approval Gate (Mandatory Revision Loop)

Before spending **any** image quota, TTS/BGM API calls, or Google Flow video credits, deconstruct the user's request into a clear, reviewable production script:

1. **Deconstruct**: extract the core learning/narrative goal, target audience, genre preset, aspect ratio, estimated duration, audio route (voice/tone/BGM), and estimated Flow credit cap.
2. **Draft structured script**: present (a) full spoken narration or dialogue lines (plus vernacular translation when source text is Classical Chinese), (b) shot-by-shot visual concept, framing scale, and cross-shot action continuity, and (c) exact on-screen subtitle/caption text.
3. **Human-in-the-loop revision loop**: pause and ask the user to confirm. Whenever the user requests adjustments (wording, pacing, tone, shot breakdown, or visual metaphors), revise the script and re-present it—**repeating until the user explicitly approves**.
4. **Unlock generation**: proceed to Stage 1–5 only after explicit user sign-off (unless the user explicitly asked upfront to skip script review and run straight through).

## Stage 1 — Audio-First Timing Contract

Lock the spoken script, speaker roles, and runtime before generating paid video clips:

- **Pluggable audio routes**:
  - **Flow-native ambience/sound only** (`compile_flow_prompts.py --no-external-audio`)
  - **User-supplied recording**
  - **Google AI Studio Gemini TTS (single-speaker or multi-speaker) + Lyria BGM** ([gemini-audio-optional.md](gemini-audio-optional.md))
  - **ElevenLabs (opt-in)** ([elevenlabs-optional.md](elevenlabs-optional.md))
- Prefer natural TTS pacing hints (`--pacing`) or modest pitch-preserving slowdown (`0.90x–0.95x`) plus clean inter-turn/inter-stanza silence over extreme per-cue time-stretching.

## Stage 1.5 — Storyboard Dramaturgy & Prompt Compilation

- **Modern educational genres**: run `scripts/plan_edu_storyboard.py --genre <id>` to build `dramaturgy_plan.json` with pedagogical visual anchors, cross-shot continuity states (`entry_state_from_prev` → `exit_state_to_next`), bilingual lines, and visual cliché traps to avoid.
- **Classical Chinese poetry/prose (mandatory)**: run `scripts/translate_classical_brief.py` so archaic clauses are deeply translated into modern Traditional Chinese vernacular and de-staged natural cinema actions before any image prompt is written.
- **Compile official Flow prompts**: run `scripts/compile_flow_prompts.py dramaturgy_plan.json --genre <id> -o compiled_flow_prompts.json` ([flow-prompt-grammar.md](flow-prompt-grammar.md)).

## Stage 2 — Optional Multi-Style Blind Selection (Style Gate)

When visual direction is open-ended, render 3–6 style candidates for one representative moment, compare caption legibility and pedagogical clarity, and lock one style with the user before full storyboard generation. Skip when the user requests direct execution or locks a preset upfront.

## Stage 3 — Reference-Locked Multi-Framing Storyboard & Semantic QA Gate

1. **Multi-framing rhythm**: alternate shot scales (`title_card` → `macro` → `close-up` → `medium` → `two-shot` → `wide`) targeting `2.5–6 s` per cut.
2. **Genre-aware negative space & 9:16 safe zones**: reserve uncluttered lower-third (`16:9`), upper-middle sweet spot clearing top 12% / bottom 22% / right 14% (`9:16`), or left/right third (`classical-poetry`). Never render Chinese/English captions or formulas inside generative stills.
3. **Character & apparatus anchors**: generate a clean portrait or workbench anchor first, then lock recurring shots via `gflow image i2i --ref` or `gflow character create --image` ([continuity.md](continuity.md)).
4. **Mandatory Storyboard Semantic & Continuity QA (`scripts/verify_storyboard_semantics.py`)**: verify every `(storyboard_image, paired_line)` pair for scientific/historical/poetic accuracy, cross-shot continuity, safe zones, and zero garbled text before spending Flow video credits.

## Stage 4 — Google Flow Video Generation

Execute via **Browser Mode** ([interface.md](interface.md)) or **Opt-in `gflow-cli`** ([gflow-cli-optional.md](gflow-cli-optional.md)):

- Pass explicit `--aspect 16:9` or `--aspect 9:16` and `--max-credits` on every billed video call.
- Choose conditioning mode deliberately:
  - **Single start-frame `i2v`** (`-i start.jpg`): safest default across camera-angle cuts.
  - **Start + End frames `i2v`** (`-i start.jpg -e end.jpg`): use only for same-camera optical/diagram/state progressions.
  - **Reference-to-video `r2v`** (`--ref` + `@Character`): ideal for multi-character dialogue scenes (`veo-lite` up to 3 refs, `omni-1.2-flash` up to 7 refs).
  - **Variable duration / `360p` pre-vis**: use `omni-1.2-flash --duration 3..15` (`--resolution 360p` for fast blocking or `720p` for delivery).
- Verify every downloaded clip immediately with `python3 scripts/inspect_media.py <clip.mp4> --decode`.

## Stage 4.5 — Pre-Assembly Video Keyframe & Cut-Boundary Gate

Run `scripts/verify_video_clips.py --manifest clip_qa_manifest.json` before Stage 5:
- Extracts aspect-preserving entry, mid, and exit keyframes (`scale=-2:480:flags=lanczos`, preserving both `16:9` and `9:16`).
- Checks moving-clip fidelity, within-clip subject/tool stability, and `Clip N exit` → `Clip N+1 entry` cut-boundary coherence (`exit code 3` blocks assembly on critical drift).

## Stage 5 — Audio Auto-Alignment & Deterministic FFmpeg Assembly

1. Run `scripts/verify_audio_and_align.py --genre <id> --audio narration.wav --lines ... --update-timeline timeline.json` to verify verbatim speech accuracy and auto-align cues with adjacent-cue clamping.
2. Assemble with `scripts/assemble_video.py timeline.json -o final.mp4 --export-srt final.srt --export-vtt final.vtt`:
   - **Anti-jitter Lanczos video + shimmer-free 3× oversampled still/title-card motion** (`gentle_push`, `gentle_pull`, `pan_right`, `pan_left`), broadcast TV-range `yuv420p` normalization across mixed JPEG/MP4 timelines, optional per-clip `crop_bottom_ratio` (`0.0–0.35`) headroom rescue for lower-edge generative artifacts, and seamless tail holds from the outgoing clip's final decoded frame.
   - **Curated transitions & J/L cuts**: `cut`, `xfade`/`fade`, `fadeblack`, `fadewhite`, `dissolve`, `smoothleft`, `wipeleft`, plus per-clip `audio_offset` (`< 0` J-cut pre-roll, `> 0` L-cut linger) preserving within-clip lip/action sync.
   - **Typography & readability**: verified `Noto Serif TC` Bold glyph coverage, Unicode vertical CJK punctuation (`︽︾﹁﹂︱`), mixed CJK/English auto-wrapping, stacked bilingual subtitles + speaker/step badges, `pill` / `scrim` / `stroke` backdrops, and `9:16` mobile safe zones.
   - **Broadcast-clean mix**: seamless crossfaded BGM looping (`bgm.loop: true`), 3-track sidechain ducking, EBU R128 `loudnorm` (`-16 LUFS` for `16:9`, `-14 LUFS` for `9:16`), `48 kHz` stereo AAC, and `alimiter=limit=0.95`.
3. Run `scripts/inspect_media.py final.mp4 --decode`, visually inspect sampled rendered frames (verifying burnt-in caption legibility and safe margins), and present final files + `.srt`/`.vtt` for user playback acceptance.
