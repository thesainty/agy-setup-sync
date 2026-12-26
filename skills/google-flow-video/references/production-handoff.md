# Multi-scene production, narration and captions

Use this reference when Flow supplies shots for a film with external narration/captions, or when the user requests a partial revision. Flow remains the visual provider; use a separately authorized audio provider when requested. If the user selects ElevenLabs, follow [elevenlabs-optional.md](elevenlabs-optional.md); otherwise this workflow does not require that service. These decisions come from a poetry-film session on 2026-10-06, not a universal model ranking.

## Prepare a concrete production contract

Record the source text, title/author, audience, ratio, duration, narration phases and output format. If the first 30 seconds must contain only recitation, make that a timeline boundary. Complete a shot-to-line mapping before generation: spoken line, literal visual anchors, intended interpretation, action, reference asset, approximate interval and acceptance criteria. Keep interpretation separate from claims about historical events.

For 「一蓑煙雨」, a generic gray cloth robe does not satisfy the literal garment: specify visibly woven grass/palm fibres, overlapping layers and hanging fringes over the shoulders and back. For 「竹杖芒鞋」, inspect the bamboo staff and visibly woven grass-rope footwear. For 「徐行」, require continuous slow walking rather than a stationary portrait. These are brief-specific examples; derive corresponding materials/actions for other briefs:

- **STEM explainer & How-To lab demo handoff**: map each spoken scientific term or procedural step (`Step 1`, `Step 2`, ...) to an observable physical anchor (e.g., white beam entering left prism face → violet bending more sharply than red on exit; or coverslip lowered at a 45-degree angle to prevent air bubbles). Keep formulas, arrows and bilingual terminology (`折射 Refraction`) out of raw generative stills and overlay them deterministically via `scripts/assemble_video.py` (`title_card` or `pill` subtitles) so symbols and Traditional Chinese characters are 100% glyph-verified.
- **Multi-speaker language dialogue & `9:16` vertical micro-lesson handoff**: store each dialogue turn's `speaker`, spoken input (`spoken_text`), primary display line (`text`), and translation (`secondary_text`) as separate fields in `timeline.json`. Synthesize multi-speaker audio (`scripts/generate_gemini_tts.py --speakers "Alex=Puck,Lin=Kore"`), verify verbatim accuracy and per-turn boundaries (`scripts/verify_audio_and_align.py --genre language-dialogue`), clamp adjacent horizontal cues so stacked bilingual pills never collide, export sidecar `.srt`/`.vtt` files, and for `9:16` reels keep all burnt-in text clear of the top 12%, bottom 22% and right 14% mobile UI chrome zones.

Inspect the reference still before generating a paid animation, then check those features throughout the motion. A correct still does not prove the moving clip retains them. Cropping may hide an incidental discrepancy but cannot replace a missing required feature.

## Character, object and visual logic

Before generating recurring subjects or connected shots, use [continuity.md](continuity.md) to define identity cards, allowed state changes and start/end states. Review both moving clips and final cut boundaries for wardrobe/prop materials, object ownership, contact, screen direction, space/time and causal order. A poetic image can be metaphorical, but its required visible detail and relationship to the spoken line must remain coherent. Record defects with timestamps and revise only the needed shots.

## Test critical pronunciation before a full voiceover

Select a native-language voice through the current provider list; do not infer quality from its name or biography. Verify available models and supported controls from the current schema and official documentation. Price one short diagnostic sample containing difficult words and a representative explanatory sentence before a full run. Use one output per comparison unless the user requests variations. Record the voice ID, model, exact speech input, pronunciation rules, language settings if actually supported, provider estimate/charge and result ID locally.

Keep display text and speech input separate. Preserve canonical Traditional Chinese poetry in subtitles while pronunciation aliases or phonetic input affect speech only. Homophone substitution is a candidate workaround, not a hard pronunciation constraint; it can alter prosody or lexical context. Do not blindly substitute every character or use approximate homophones with the wrong tones. Verify the intended reading against an authoritative dictionary, including polyphones, literary usage and regional readings.

In a controlled test change one factor: voice, model, script aliases or phonetic controls. Keep the others fixed and record uncontrolled variability. Repeated user-reported failure is evidence to stop the same approach and reconsider the model/engine, not permission to regenerate indefinitely. Produce another focused sample only when the next change addresses the observed failure and fits the authorized budget. User selection of a voice or instruction to finish is not a statement that its pronunciation passed.

If listening is unavailable, say so before expensive iteration and request concise wrong words/timestamps when needed. ASR can locate speech and expose possible omissions, but homophone-matched transcription cannot verify consonants, vowels or tones. A waveform, completion status or successful decode is not a listening pass. Do not describe a final render as pronunciation-correct without an actual listening result.

As of the 2026-10-06 documentation check, ElevenLabs Multilingual v2 supported aliases but not inline IPA; v4 supported slash-delimited IPA and dictionary phoneme rules. In this session the connector exposed voice/language fields but not dictionary locators; v4 inline IPA produced a sample and the final voiceover. The user subsequently confirmed the selected native Mandarin voice with inline IPA pronunciation passed for this poetry-film case; this is user listening acceptance, not an independent assistant listening test or a general model ranking. Recheck both docs and the actual tool contract before use. Setting a language can constrain language choice; it does not independently guarantee the correct tone for each word.

If aliases fail, consider supported phonetic controls, a Chinese TTS engine with explicit tone-bearing pinyin, or a correct source recording followed by voice conversion. Check account access, voice/tag compatibility, cost and authorization before changing providers. None of these routes is proven correct merely by documentation support.

Official references (checked 2026-10-06):
- [ElevenLabs pronunciation controls by model](https://elevenlabs.io/blog/pronunciation-dictionary-guide)
- [ElevenLabs TTS API](https://elevenlabs.io/docs/api-reference/text-to-speech/convert)
- [Google Cloud supported phonemes, including Taiwan Mandarin pinyin](https://docs.cloud.google.com/text-to-speech/docs/phonemes)
- [ElevenLabs voice conversion and pronunciation correction](https://elevenlabs.io/docs/eleven-creative/playground/voice-changer)

## Assemble without damaging accepted work

If only visuals are rejected, reuse accepted audio; stream-copy it when possible and compare extracted audio-stream hashes. If only voice is rejected, reuse the accepted visual source and shot timeline. When revised subtitles require re-rendering, compare the source/timeline and inspect final frames; do not claim the encoded video stayed identical. Preserve the previous deliverable separately.

Align speech by sentence/paragraph and inspect the resulting timing. Fit paragraphs to meaningful visual boundaries using modest pitch-preserving speed adjustment, then update caption cues. Inspect and reconsider outlier speed factors rather than imposing a universal safe numerical threshold. In the case session, forcing every new phrase into old cue windows required more than 2x speed on one line; paragraph alignment avoided that local rush. Padding should hold the picture/caption through a pause, not stretch the final syllable across silence. Use ASR only for timing; keep source text authoritative and review omissions/extra words before substituting audio.

Check the title, author, phase labels and final caption against the actual timeline. If exact Chinese text matters, overlay it in an editor rather than trusting generative lettering. Verify font collection face and Traditional Chinese glyph coverage; a font filename or family name is insufficient. Inspect rendered glyphs and punctuation at output size. In the case session, one Songti collection face failed while a Traditional Chinese face worked; select by actual coverage, not a hard-coded face index. Check caption bounds, chronological cue times, readability and the recitation/explanation boundary. Burning captions and embedding an SRT-derived subtitle track are distinct delivery choices.

## Delivery evidence

Record separately: provider completion, downloaded artifact, actual codecs/dimensions/duration, full decode, visual sampling/playback coverage, subtitle checks, pronunciation listening and user acceptance. Mark unavailable checks as open, not passed. If raw artifacts are no longer present, label retrospective summaries as conversation-derived and do not invent current hashes or file existence.

Keep generated media, signed URLs, account/workspace IDs and session-specific asset mappings in local task records. Reusable skill references can contain sanitized lessons and bounded observations. Do not publish the user's media or private links as evidence without authorization.

For native-first editing decisions, local tool limits, subtitle/mix/delivery modules and advanced workflows, read [platform-workflow.md](platform-workflow.md).
