# Optional ElevenLabs companion

Use only when the user selects ElevenLabs for narration, poetry recitation, dubbing or voice conversion alongside Flow. This skill remains independently usable for visuals, supplied audio and Flow-native sound. Do not activate a paid external provider just because a video can benefit from narration.

## Select the audio route

| Brief / available asset | Route |
| --- | --- |
| Visuals only, no external speech requested | Keep ElevenLabs off; follow the requested Flow sound/silence brief |
| User supplies an accepted recording | Reuse that recording; ElevenLabs is unnecessary unless conversion/correction is requested |
| Flow-native ambience/dialogue requested | Use supported Flow controls and check actual output; no automatic second voiceover |
| Narration requested without a provider choice | Propose an appropriate route; resolve paid-provider selection and budget before charging |
| ElevenLabs explicitly selected | Use its current connector/tools or separately authorized API, with a short pronunciation test before full speech |
| Accepted speech with a requested different timbre | Consider supported voice conversion; retain source performance and recheck words/timing |

Do not clone a voice, change subscriptions, create credentials or switch to a new paid provider merely to complete this optional stage. Follow the task's actual authorization. If access is missing, preserve the script and visual work, explain the audio blocker and request only the missing access/choice. Do not label a silent render as the requested completed narrated film. If the user elects to omit external audio, deliver the authorized visual result without requiring ElevenLabs.

## Connect through available capabilities

Read the relevant ElevenLabs skill when present: text-to-speech for narration/recitation, voice-changer for speech-to-speech, or dubbing only when translation/dubbing is actually requested. Discover current tools and schemas; preserve the user's exact voice choice by resolving the current voice list. Record the returned voice ID rather than guessing from a name, another language's similarly named voice or stored identifiers. Do not hard-code voice IDs, account IDs or expiring asset URLs in this skill.

For a connector that offers these capabilities, use available-voice/model discovery, model guide/schema, estimate-only pricing, single-output speech generation, run-status polling and result display/download. The specific tool names and fields vary; inspect the current contract rather than replaying an old session. In the tested connector, generate-speech defaulted to multiple variants, so a one-sample comparison explicitly requested one output. An estimate-only call does not authorize a charge. After submitting once, poll the returned job/session; do not resubmit to recover a pending view or expired download URL.

If several audio nodes will feed a provider composition, keep them in the same project/flow when the API requires it. An ElevenLabs flow and a Google Flow project are different services: sharing a title does not connect their assets. Local assembly is also valid when authorized; record which ready/downloaded audio belongs to which script section and use supported file exports/uploads. Do not assume a Flow custom tool or asset picker will accept an ElevenLabs node directly.

## Prepare speech and acceptance

Use the pronunciation and caption rules in [production-handoff.md](production-handoff.md), including difficult-word sampling, authoritative readings, aliases/IPA capability checks and ASR limitations. Keep voice, model, script and pronunciation controls distinct in experiments. A native Chinese label is not proof of accurate tones.

When a timing contract separates recitation and explanation, preserve separate speech sections. Keep canonical Traditional Chinese display text and pronunciation-adjusted speech input as separate records so aliases/IPA never leak into captions or title cards. Generate a short representative sample first and record listening acceptance. Explicit user acceptance applies to that sample/case; recheck new critical words in a longer script. If the user authorizes a final render before listening completes, deliver with the open status rather than inventing a pass.

The 2026-10-06 poetry-film case used a selected Mandarin voice with inline IPA after earlier alias trials; the user later confirmed pronunciation passed. Treat this as a case-specific user listening result, not a default voice choice or a guarantee for all Mandarin scripts. Check current model/voice compatibility before reusing the approach.

Track budgets independently. Record the user's limit and unit, provider estimate/unit/currency, actual returned charge and remaining authorized amount, including samples and revisions. If the user specifies tokens while the provider bills characters/credits, resolve the mapping or a concrete billing-unit ceiling before charging; do not assert compliance from numerical comparison alone. Flow points do not pay for ElevenLabs. Estimates, actual charges and refunds are separate observations.

## Integrate without duplicate speech

Assign track roles before assembly: external speech in the foreground, optional music underneath, and Flow ambience at an appropriate level. Inspect whether Flow clips contain unwanted generated speech; retaining it under a second narrator creates duplication/conflict. Mute/remove only the requested conflicting audio and preserve accepted sound where possible. State the final mixer source rather than assuming all Flow audio is clean ambience.

Fit speech to sentence/paragraph boundaries, inspect tempo outliers, and update caption timing after a voice change. Preserve the visual shot timeline when it is accepted; verify any retiming needed for the brief. Check clipping, transitions, head/tail silence, loudness balance, dialogue audibility, spoken order, subtitles and the recitation/explanation boundary. Technical metering/decode can verify structure or peaks, while pronunciation and intelligibility require listening.

Use [continuity.md](continuity.md) to keep picture/word meaning coherent during audio integration. A shot depicting the cape must coincide with its spoken line; subtitle retiming alone cannot fix an image that now contradicts the speech.

## Minimal local handoff record

Maintain these fields in the task's local record; use null/open for unavailable findings. This is a checklist, not a required connector payload or installed runtime dependency:

- Audio route: disabled / supplied / Flow-native / ElevenLabs; user's choice and authorization.
- Script sections: canonical display text, exact speech input, critical readings and pronunciation rules.
- Provider selection: voice name/ID, model, supported parameters actually used, project/flow and returned job/asset IDs.
- Budget: user unit/limit, conversion if established, estimate, actual charge and cumulative total per service.
- Media: ready status, supported export, local file metadata, duration and section-to-file mapping.
- Timeline/mix: accepted picture source, recitation boundary, paragraph timing, speech/music/ambience roles and subtitle artifact.
- Acceptance: provider completion, technical/decode, visual continuity, subtitle checks, listening method/result, user acceptance and unresolved issues.

Keep credentials, signed URLs, account/workspace identifiers and generated media out of the reusable skill/repository. Reuse approved tracks during partial revisions; delivery of a final file must accurately describe each acceptance status.

## Optional-route behavioral scenarios

These scenarios are specified for future evaluation; no new paid media generation was run for this integration update:

1. Visual-only task with no ElevenLabs access: complete the Flow task without loading/requesting audio access.
2. Accepted user audio: reuse it without paid TTS unless conversion is requested.
3. Narration without a provider choice: resolve the route/cost without silently choosing paid ElevenLabs.
4. Explicit ElevenLabs choice with a budget: retain authorization, price one sample and avoid repeated confirmation.
5. Missing ElevenLabs access: continue independent authorized visuals, preserve the script, mark external speech blocked.
6. A generated sample with no listening: mark pronunciation open; do not promote completion/decode to a pass.
7. Audio-only revision with accepted images: preserve visual sources, update paragraph/caption timing and recheck word-picture alignment.
8. Flow clips with generated dialogue plus external narrator: prevent duplicate speech according to the sound brief.

For native-first editing decisions, local tool limits, subtitle/mix/delivery modules and advanced workflows, read [platform-workflow.md](platform-workflow.md).
