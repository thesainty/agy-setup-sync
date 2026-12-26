# Validation status — 2026-09-30

Live testing used the signed-in user's Flow project with an explicit limit of 500 credits and no purchase. Account balance was 1,050 before the experiment and 798 after six video submissions: 252 credits consumed. Quoted costs were Omni 12, Veo Quality 100, Veo Fast 20, Veo Lite 10, a Lite start-frame revision 10, and a Quality start-frame revision 100. Costs and model availability can change by account and date.

| Capability | Evidence | Status |
| --- | --- | --- |
| Project and media organization | Named Flow Lab project, generated image/video cards, named scene, saved custom tool | Verified |
| Direct video settings | Model, 影格/素材, 16:9, x1, live quoted credits observed | Verified in this account |
| Image generation | Nano Banana 2 still I01, 16:9, quoted 0 credits; JPEG 1376×768 inspected | Verified |
| Text-to-video | Four baseline submissions, each ready, downloaded; Omni identified as V01 | Verified |
| Per-model baseline ranking | Non-Omni card pages did not expose a dependable model label after submission | Attribution unresolved |
| Start-frame conditioning | I01 selected as 開始 frame; V05 Lite and V06 Quality generated from identical prompt | Verified |
| Video file integrity | All six originals decoded; each 8 s, 1280×720, H.264 24 fps plus AAC stereo 48 kHz | Verified technical properties |
| Visual comparison | Two-frame-per-second contact sheets for all clips; V05/V06 also played side by side in custom tool | Sampled visual review |
| Audio meaning | Audio streams exist and decode, but requested ambience/no speech was not independently heard or transcribed | Open |
| Scene assembly/export | V06 added as one eight-second clip; exported scene MP4 matched V06 SHA-256 byte for byte | Verified |
| Custom tool | Saved/reopened Film Compare Lab; loaded two Flow videos, displayed 1280×720 and 8 s, and played side by side | Core preview verified |
| Custom-tool JSON export | Download button clicked, but no JSON appeared in the observed Downloads folder | Unverified / possible tool defect |
| Characters and templates | UI/catalog inspected; no representative generated character or template media output | UI only |

## Chosen output and limits

V06, **Veo 3.1 Quality with I01 as start frame**, was chosen as the best visual composition in this experiment. The lantern stayed complete and rose through the open blue sky while the terrace, roofs and mountains remained coherent in sampled frames and side-by-side playback. V05 Lite made the lantern more prominent; both were viable. The preferred original file had SHA-256 `0c1819f4e722e319b5322db96c8f17a5709b60d5d3db049555d7cc5109095872`; the Flow scene export had the same hash. The tested result is not a universal model-quality claim or a statistical comparison.

Reference still: [I01-reference.jpg](../evidence/I01-reference.jpg). Comparative sampled frames: [V05-contact.jpg](../evidence/V05-contact.jpg) and [V06-contact.jpg](../evidence/V06-contact.jpg). Original MP4s and private project/session details remain in the user's local task artifacts rather than this source package.

The helper `scripts/inspect_media.py` checks media structure and decode integrity. Its synthetic fixture test verifies only the script; the real Flow files are the evidence for video generation. Do not turn a passing decode or visible audio waveform into a claim that sound content is correct.


## Poetry-film retrospective — 2026-10-06

This section is reconstructed from the production conversation. The original task directory was absent during the skill update, so its files, hashes and screenshots were not reverified. It records bounded observations and user feedback, not a new live qualification run.

| Area | Conversation evidence | Limit / resulting decision |
| --- | --- | --- |
| Multi-scene production | First 30 s recitation, later explanation; title and Traditional Chinese captions; about 136.5 s final file reported | Preserve timing contract and separate source text from speech input |
| Budget | 12 Fast clips at observed 20 credits (240), then three replacements (60); Flow total 300 | Dated account-specific costs; maintain revision reserve and separate audio budget units |
| Literal imagery | User rejected a cloth robe for 「一蓑煙雨」; replacement straw cape, staff/grass footwear and slow walking were generated | Reference correctness and moving-clip persistence need independent checks |
| Asset recovery | Individual download observation failed; project ZIP supplied the clips | Validate/archive allowlist; no hidden endpoint replay or paid re-generation |
| Visual-only revision | Original audio stream hash equality was reported after replacement shots | Hash claim is historical; compare current extracted streams when repeating |
| Chinese captions | Font collection face/glyph issue was corrected after rendered inspection | Verify actual face and output, not font filename alone |
| Audio feedback | User repeatedly reported extensive wrong pronunciation after initial voice and alias trials; alternate voices were tested | ASR/timing matches were not sufficient; require listening before calling readings correct |
| IPA pronunciation route | Short IPA sample and complete final voiceover were generated with a selected Mandarin voice; user subsequently explicitly confirmed pronunciation passed | User listening acceptance for this case; no independent assistant listening verification or general model superiority claim |
| Final alignment | More than 2x per-cue acceleration found; replaced with paragraph timing and new captions | Preserve visuals but adapt captions to new speech; inspect tempo outliers |
| Final render | 1280×720 H.264/AAC/mov_text and full decode reported; user later confirmed Mandarin readings | Technical delivery and case-specific user pronunciation acceptance; original artifacts still not reverified in this update |

The reusable lessons are in [production-handoff.md](production-handoff.md) and [browser-recovery.md](browser-recovery.md). No original media, account identifiers or private result URLs are included in this retrospective.


## Continuity guidance update — 0.4.1

The user requested explicit person/object detail consistency and visual logic. [continuity.md](continuity.md) adds identity cards, per-shot start/end-state ledgers, within-clip contact/occlusion checks, cross-cut spatial/causal checks, defect triage and eight behavioral acceptance scenarios. This is a workflow specification checked for structure and links; no new paid generations or independent temporal/creative qualification tests were performed for this update.


## Optional ElevenLabs integration — 0.5.0

The user requested an optional companion mechanism. [elevenlabs-optional.md](elevenlabs-optional.md) specifies opt-in routing, available capability discovery, separate budgets, one-sample pricing/generation, canonical text versus speech input, completion/listening status, mixing and missing-access behavior. Eight behavioral scenarios are listed for future evaluation. The earlier poetry-film case has user pronunciation acceptance; the generic optional routing introduced here has only static structure/link/synchronization checks, with no new paid end-to-end qualification run.

## Three-platform workflow — 0.6.0

The user confirmed incorporation of the proposed modules with Google Flow, local agent tooling and optional external audio capability boundaries. [platform-workflow.md](platform-workflow.md) records native-first routing, core versus advanced modules, current-documentation versus live/connector support, and explicit technical/visual/listening evidence. Structure, relative links and source/installed/remote synchronization are checked separately; the pending behavioral scenarios have not been executed and no new paid media was generated.

## Antigravity pipeline, `gflow-cli` & assembly script — 0.7.0 (2026-12-13)

Live end-to-end validation ran a 4-shot *Chunxiao* (《春曉》) poetry film pilot within an explicitly authorized 50-credit ceiling (actual spent: **40 credits** across 4 `veo_3_1_lite` clips at 10 credits each, 0 retries). Private media, project IDs and account identifiers remain in the user's local task workspace and are excluded from this repository.

| Capability | Evidence | Status |
| --- | --- | --- |
| FFmpeg assembly unit test | `scripts/test_assemble_video.py`: 1080p24 Lanczos scaling, `cut`/`xfade`/`fadeblack`, vertical TC poetry, 3-track sidechain ducking + `alimiter`, `inspect_media.py --decode` | Verified (synthetic) |
| Traditional Chinese `.ttc` font coverage | Caught and fixed macOS `Songti.ttc` index-0 SC glyph drop via per-character `getmask()` verification; selected `Apple LiSung` TC face | Verified |
| 4-style blind selection & 4-shot storyboard | Generated 4 styles (`image-generator`), user selected natural cinema still, expanded to macro/close-up/medium/wide with negative space & continuity | Verified |
| `gflow-cli 0.117.0` upload-consent gate | Initial `gflow video i2v` failed loudly with `exit_code: 46` (`UploadConsentRequiredError`, `charged: no`) until account owner accepted Flow's one-time upload terms in `flow.google.com` | Verified |
| `gflow-cli 0.117.0` single start-frame `i2v` | 4 sequential `veo-lite` (`16:9`, `--count 1`, `--max-credits 10`) clips generated and downloaded; each 1280×720 H.264 24 fps 8.0 s + AAC 48 kHz stereo; all passed `inspect_media.py --decode` | Verified |
| Final 1080p24 assembly (`assemble_video.py`) | Rendered 22.2 s 1920×1080 24 fps H.264 + AAC 48 kHz MP4 with vertical TC poetry; passed `--decode`; sampled frames visually checked (caught and fixed `・` missing glyph & column spacing) | Verified technically & visually (sampled) |
| Audio listening acceptance | Native Veo ambience streams decode cleanly; independent listening verdict on the final 22.2 s film awaits user playback | Open (pending user playback) |
| `gflow-cli` MCP server & `gflow video chain` | Documented from installed CLI help (`0.117.0`); not executed in this live run | Unverified |

## Multi-genre public release qualification — 1.0.0 (2026-12-13)

Live end-to-end validation executed all **6 canonical educational video genre presets** (`stem-explainer`, `history-doc`, `language-dialogue`, `micro-lesson-vertical`, `howto-lab-demo`, `classical-poetry`) plus expanded synthetic unit tests (`scripts/test_assemble_video.py`). All private media, session profiles, project UUIDs and account emails remain strictly outside this repository.

| Capability | Empirical Evidence | Status |
| --- | --- | --- |
| Offline unit test suite (`scripts/test_assemble_video.py`) | `16:9` & `9:16` (`1080×1920`) assembly, broadcast TV-range `yuv420p` across mixed JPEG/MP4 timelines, `vertical_9_16` safe-zone bounds, mixed-font-size vertical column spacing (`>= 30 px` clearance), `.ttc` Traditional Chinese face discovery & vertical punctuation corner-offset fallback, 2-line orphan-free caption rebalancing, `crop_bottom_ratio` headroom crop (clips & `title_card`) & range guard, video-stream duration probing & overrun guard, `push_in`/`pan` 3× oversampled still motion with `settb=AVTB`, smooth optical `dissolve`/`xfade`, `transition_duration < min(prev, next)` guard, J/L-cut `audio_offset`, BGM looping (`-stream_loop` & `acrossfade`), sample-aligned `adelay` + `asetpts=N/SR/TB` sidechain ducking (continuous post-VO tail BGM `> -45 dBFS`), EBU R128 `loudnorm` + 15 ms cut micro-fades, `.srt`/`.vtt` export, `atempo` range guard, and sequential repeated-line audio alignment | Verified (synthetic) |
| Same-camera Start + End Frame `i2v` (`-i` + `-e`) | `stem-explainer` Shot 01 interpolated optical prism refraction/dispersion smoothly across same-camera `start` and `end` frames (`veo-lite`, 10 credits); seamless tail hold extracted from final decoded frame of Shot 03 (`32.0 s` total, exercising BGM crossfade loop > `30.77 s` Lyria clip) | Verified |
| Storyboard semantic & continuity gate (`verify_storyboard_semantics.py`) | Caught prism spatial jump on `stem-explainer` Shot 02 pre-spend; targeted `i2i` still repair resolved continuity before spending video credits | Verified |
| Reusable Flow Characters + `r2v` + Multi-Speaker Gemini TTS | `language-dialogue` registered two Character entities (`gflow character create --image`, 0 credits), generated `r2v` shots (`veo-lite`, 10 credits/clip), and synthesized 2-speaker English dialogue via both native `MultiSpeakerVoiceConfig` and per-turn stitched modes (`Puck` + `Kore`) | Verified |
| Video prompt `"subtitles"` token hazard & `crop_bottom_ratio` rescue | `verify_video_clips.py` and cue-midpoint frame audit caught lower-edge phantom bar / gibberish text on initial `language-dialogue` `r2v` clips whose prompts mentioned `"reserved for subtitles"`; `compile_flow_prompts.py` removed `"subtitles"`/`"captions"` nouns for future generations, and `assemble_video.py` `crop_bottom_ratio` (`0.155` / `0.105`) cleanly eliminated the lower-edge artifacts from existing headroom clips at 0 extra credits | Verified & mitigated |
| `9:16` `omni-1.2-flash` (`360p` pre-vis + `720p` variable duration) | `micro-lesson-vertical` (`1080×1920`) verified `4 s` `360p` draft blocking, `exit 45` pre-submit credit-cap refusal (`9 s` quoted 27 > 25 cap, `charged: no`), `exit 6` credit-free recovery (`gflow data download <UUID>`), and `3 × 7 s` `720p` clips (observed 21 credits/clip) + final-frame tail hold assembled at `-14.0 LUFS` within mobile UI safe zones | Verified |
| Archival `pan` still cards, J/L cuts, `scrim` & `Step N` badges | `history-doc` (`scrim`, `crop_bottom_ratio` full-bleed archival JPEG `title_card` & `pan` card normalized to TV-range `yuv420p`, `-0.45 s` J-cut, `32.2 s`) and `howto-lab-demo` (reference-locked workbench `i2i` → `i2v`, `start`-trimmed clean optical entry, `Step 1..3` badges, `+0.40 s` L-cut, `28.3 s`) passed full `--decode` and dense multi-frame visual/audio inspection | Verified |
| Stage 1.5 classical dramaturgy & vertical CJK punctuation | `classical-poetry` (《山居秋暝》 `25.0 s`, plus 《春曉》 and 《滿江紅》 pilots) verified `translate_classical_brief.py`, prelude-aligned shot-to-verse pacing, `Noto Serif TC` Bold glyph coverage, Unicode vertical punctuation (`︽︾︱`) with `textbbox` column-axis centering, automatic mixed-size vertical column spacing (`68 pt` title + `46 pt` author byline), and Lyria guqin/xiao BGM | Verified |
| Unexecuted CLI surfaces | `gflow mcp`, `gflow serve`, `gflow video chain`, `gflow video extend`, `gflow video edit`, `gflow video upscale --scale 1080p`, and `gflow movie` are documented from `gflow-cli 0.117.0 --help` without live billed runs in this qualification | Documented (`--help` verified; live run unexecuted) |
| Final human listening & creative sign-off | Multimodal `verify_audio_and_align.py` verified verbatim lexical accuracy across all 6 narrations/dialogues, while subtle Mandarin tone prosody and creative sign-off remain explicit human playback checks | Open (pending user playback) |
