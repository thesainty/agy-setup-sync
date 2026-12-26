---
name: google-flow
description: Create, compare, revise, organize and export images, videos, characters, scenes and educational or cinematic short films through the Google Flow browser interface or optional gflow-cli backend, with multimodal verification gates and deterministic FFmpeg assembly. Use when the user requests Google Flow production, educational video generation, or workflow testing.
metadata:
  version: 1.0.0
---

# Google Flow Skill for Education

Operate the user's identified Flow tab (or the opt-in `gflow-cli` backend when installed and authorized) to complete the requested creative or educational output. Inspect current controls: account availability, models, costs and duration options change. The bundled evidence records observed behavior, not a promise that every account has the same features.

## Route the work

- 6 built-in educational video genre presets (`stem-explainer`, `history-doc`, `language-dialogue`, `micro-lesson-vertical`, `howto-lab-demo`, `classical-poetry`): read [genre-presets.md](references/genre-presets.md) (`scripts/genre_presets.py --list`).
- Generation, references and export in Browser Mode: read [interface.md](references/interface.md).
- Repeated quality improvement or model comparisons: read [video-testing.md](references/video-testing.md).
- Recurring people/apparatus, 180-degree dialogue eyelines, lab-step object permanence or multi-shot visual logic: read [continuity.md](references/continuity.md).
- Optional Google AI Studio Gemini TTS (single-speaker & multi-speaker dialogue, voice/tone/pacing/emotion) and Lyria BGM: read [gemini-audio-optional.md](references/gemini-audio-optional.md).
- Optional ElevenLabs narration/recitation or voice conversion, when requested: read [elevenlabs-optional.md](references/elevenlabs-optional.md).
- Native versus local editing decisions, three-platform limits and advanced post-production: read [platform-workflow.md](references/platform-workflow.md).
- End-to-end educational & narrative short-film pipeline (genre selection, audio-first pacing, storyboard planning / classical-to-vernacular dramaturgy, verification gates, `16:9` & `9:16` FFmpeg assembly): read [short-film-pipeline.md](references/short-film-pipeline.md).
- Official Google Flow, Veo 3.1 & Omni prompt grammar (`i2v` single start-frame, `start_end_frames`, `r2v` ingredients & `@Character`, `t2v`, `Audio:` foley syntax): read [flow-prompt-grammar.md](references/flow-prompt-grammar.md).
- Optional `gflow-cli` CLI/MCP batch engine (`i2v`, `r2v`, `t2v`, `omni-1.2-flash` variable duration & `360p` pre-vis, `character`, `chain` vs `extend`, `upscale`, `movie.toml`): read [gflow-cli-optional.md](references/gflow-cli-optional.md).
- Multi-scene films, external narration, bilingual/Chinese captions, `.srt`/`.vtt` delivery or partial revisions: read [production-handoff.md](references/production-handoff.md).
- Characters, scene editing, collections and custom tools: read [assets-and-tools.md](references/assets-and-tools.md).
- Missing editor controls, slow jobs or downloads: read [browser-recovery.md](references/browser-recovery.md).
- Evidence and current validation limits: read [validation.md](references/validation.md). Do not describe unexecuted plans as tested strategies.

## Optional external audio

External audio providers (Google AI Studio Gemini TTS / Lyria under [gemini-audio-optional.md](references/gemini-audio-optional.md) and ElevenLabs under [elevenlabs-optional.md](references/elevenlabs-optional.md)) are opt-in companions, not prerequisites for this skill. Keep them off for visual-only work, user-supplied audio or Flow-native sound (`scripts/compile_flow_prompts.py --no-external-audio`) unless the user selects an external audio route. Propose an external provider only when useful and resolve provider/budget authorization before charges; retain an existing explicit choice without asking again. Keep canonical display text, secondary bilingual text, speech input, audio assets, timing and listening acceptance state separate. Missing audio API access blocks only the external-audio stage; continue independent authorized visual work and report the missing audio clearly.

## Production workflow

1. **Deconstruct the brief & draft the script**: derive the subject, learning/narrative objective, audience, aspect (`16:9` or `9:16`), target runtime, genre preset ([genre-presets.md](references/genre-presets.md)), audio route, spoken script, shot-by-shot visual & action continuity outline, subtitle copy, and estimated credit budget.
   - For modern educational briefs, plan shots and cross-shot continuity via `scripts/plan_edu_storyboard.py --genre <id>`.
   - For Classical Chinese poetry or prose (文言文／古詩詞), **first perform deep vernacular translation, metaphor unpacking, and de-staged natural cinema dramaturgy** (`scripts/translate_classical_brief.py`) before drafting visual shots.
   - For recurring characters, lab apparatus or multi-speaker scenes, define identity anchors and a per-shot state ledger ([continuity.md](references/continuity.md)).
2. **Mandatory Script Approval Gate (revision loop before generation)**: present the deconstructed brief, full spoken script, shot-by-shot visual/action plan, and credit estimate to the user **before generating any TTS/BGM audio, storyboard images, or Google Flow videos**.
   - If the user requests any edits (wording, tone, pacing, visual metaphors, shot count, or continuity details), revise the script/plan and present it again for confirmation—**looping until the user explicitly approves**.
   - Only unlock downstream generation stages after explicit user sign-off (unless the user explicitly instructs upfront to skip script review and run directly).
3. Select or create the Flow project, then record its name and URL locally. Preserve unrelated project assets.
4. Inspect live generation settings and displayed cost. Respect an existing budget authorization; otherwise establish scope before iterative testing. Always enforce `--max-credits` in `gflow-cli` and track video credits, daily image quotas, and external audio API usage separately in their actual units. Never treat elapsed time or defaults as approval after an operation is rejected.
5. Compile mode-compliant prompts (`scripts/compile_flow_prompts.py`) following [flow-prompt-grammar.md](references/flow-prompt-grammar.md):
   - Always specify `--aspect 16:9` or `--aspect 9:16` explicitly (`gflow-cli` defaults `--aspect` to `9:16`).
   - Prefer **single start-frame `i2v`** (`開始` populated, `結束` empty) across camera-angle cuts; use **start+end frames** (`-i` + `-e`) only for same-camera optical/diagram/state progressions; use **`r2v`** (`--ref` ingredients / `@Character` entities) for multi-character scenes; use **`omni-1.2-flash`** (`--duration 3..15`, optional `--resolution 360p` pre-vis or `720p` production) when variable clip lengths or fast blocking are needed. Never pass `--resolution` on Veo 3.1 models.
6. Verify storyboard stills BEFORE spending video credits (`scripts/verify_storyboard_semantics.py --genre <id>`), checking scientific/historical/poetic alignment, cross-shot continuity, `16:9` lower-third or `9:16` mobile UI safe zones, and zero garbled AI text.
7. Submit once per shot, record model/mode/aspect/cost/job handle, download completed clips, and verify technical decode (`scripts/inspect_media.py <clip.mp4> --decode`).
8. Run the pre-assembly moving-clip gate (`scripts/verify_video_clips.py --manifest clip_qa_manifest.json`) across aspect-preserving entry/mid/exit keyframes and cut boundaries. Iterate only against named defects within budget.
9. For narrated or dialogue films, run `scripts/verify_audio_and_align.py --genre <id> --update-timeline timeline.json` (verbatim accuracy gate + measured cue timestamps + adjacent-cue clamping), then assemble deterministically with `scripts/assemble_video.py` (anti-jitter Lanczos scaling, shimmer-free 3× oversampled still/title-card motion, curated `xfade` transitions, J/L-cut `audio_offset`, `Noto Serif TC` Bold glyph verification, vertical CJK punctuation, mixed CJK/English auto-wrapping, stacked bilingual subtitles + speaker/step badges, `pill`/`scrim`/`stroke` backdrops, `9:16` safe zones, `.srt`/`.vtt` export, seamless BGM looping, 3-track sidechain ducking, and EBU R128 loudness normalization). Verify the rendered deliverable (`scripts/inspect_media.py <final.mp4> --decode` + sampled rendered frame inspection) and leave final human listening acceptance explicit.

## Execution boundaries

Use the browser controls available in the session or the opt-in `gflow-cli` backend under [gflow-cli-optional.md](references/gflow-cli-optional.md) when installed and requested. In Browser Mode, pause for a human-in-the-loop handoff when Google sign-in or bulk drag-and-drop into Flow's Uploads library is cleaner than driving OS file pickers; in `gflow-cli` mode, never run `gflow auth accept-upload-terms` on the account owner's behalf. Ground browser locators in the live accessibility tree, DOM or screenshot. Keep private session identifiers, emails, project UUIDs, API keys and generated media out of public repositories.
