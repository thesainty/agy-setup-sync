# Controlled video improvement

This is an execution protocol informed by a six-submission lantern experiment on 2026-09-30. Its winner is only the best reviewed candidate for that brief; see validation.md.

## Define quality before spending

Set observable acceptance criteria suited to the brief. For the lantern test: exactly one lantern, stable paper shape, continuous slow ascent, no invented cuts, coherent camera movement, stable roofs and mountains, plausible reflections, requested ambience and no unwanted speech/text. A quality label or high resolution alone does not prove these criteria.

Use one prompt across models for an initial comparison. Keep ratio, output count, references and comparable duration constant where the UI allows it. Record differences that cannot be controlled. A single sample is a candidate comparison, not a statistical model ranking.

## Continuity and scene logic

For recurring people/objects and connected actions, use [continuity.md](continuity.md). Define stable details and allowed changes before submission; inspect identity, object persistence, grip/contact, occlusion and geometry during playback. Review adjacent cut boundaries and the delivered composition for screen direction, gaze, handoffs, weather/light progression and narrative cause/effect. Sampled frames cannot prove temporal contact. Use criterion-specific passed/failed/open/not-applicable findings with timestamps.

## Experiment sequence

1. Produce a low-cost baseline with the intended duration and final-use framing. Inspect the whole clip before changing anything.
2. Compare a second available model with the same brief. Reserve budget for at least one defect-driven revision and final export.
3. If identity/composition varies, test a reference image as a starting frame. Inspect what changed relative to the text-only baseline.
4. If motion or camera instructions conflict, simplify to one action and one movement. If the ending is wrong, state the intended final position or test an end frame when available.
5. Re-run the most promising revised configuration if variability is consequential and budget permits. Do not keep generating merely to exhaust a quota.

Example baseline prompt, tested once each with Omni 1.1 Flash and Veo 3.1 Lite/Fast/Quality at 16:9, x1:

> An 8-second cinematic single continuous shot, 16:9, photoreal. Blue hour immediately after rain in a quiet historic mountain town in Taiwan. One ivory paper sky lantern with a warm amber flame begins hovering 40 cm above a wet stone terrace. Over the shot it rises slowly and steadily by about two metres, drifting slightly right; the same single lantern retains its shape and paper folds throughout. The camera performs one very slow dolly forward with a gentle upward tilt to follow it, revealing layers of traditional tiled rooftops and misty green mountains. Cool blue ambient light, warm practical window lights reflected in puddles, realistic damp stone and translucent paper, restrained cinematic contrast, 35mm natural perspective. End with the lantern still visible against the open blue sky. Sound: quiet evening insects, gentle distant wind and subtle paper rustle; no dialogue or music. No cuts, no speed ramps, no additional floating lanterns, no people, no signs or on-screen text.

## What the live comparison taught

The text-only candidates all produced an apparent single continuous ascent, but some opened with an oversized lantern, and one cropped the lantern for several opening frames. A generated still used as the **start frame** gave a more controlled opening composition. In the tested UI: choose **影片 → 影格 → 開始**, select the existing image, enter a motion prompt, confirm model/ratio/x1/quoted cost, then submit. The start-frame slot cleared after submission, so reselect it for a controlled model comparison.

The reference-conditioned Lite and Quality clips both kept the lantern intact and in frame. The Quality clip was chosen for its more restrained final framing; Lite kept a larger, more prominent lantern. This is a creative judgment from one sample per configuration, not a general ranking of model families. Both original files were 8 seconds, 1280×720, 24 fps with AAC stereo. The scene export from the Quality clip matched its original SHA-256 exactly.

The three non-Omni text-only assets were downloaded after generation, but the reviewed asset pages did not show their model identities. Keep their visual observations anonymous as candidate 02/03/04. Capture the model-to-asset mapping during submission in future work; never assign it later from grid order.

## Meaning-driven and partial revisions

For narration-led videos, use [production-handoff.md](production-handoff.md) before generating all shots. Define literal materials, props and actions as acceptance criteria as well as atmosphere. Verify the reference image, animate only the needed replacements, and inspect temporal persistence. Repeat shots and cuts can create continuity defects even if individual clips look good; review the assembled sequence.

Preserve the user's accepted scope: a visual-only correction should retain accepted audio; an audio-only correction should retain visuals. Budget the targeted replacements separately and include them in cumulative provider totals. Do not infer audio acceptance from a request to finish rendering.

## Record facts and judgments separately

For each candidate record: ID, project asset URL, status, prompt, model, reference IDs, settings, quoted credit cost, actual file properties, playback observations and next decision. Count retries in the budget; do not assume failed jobs are free or refunded without checking.

Optional manual 1–5 ratings may cover composition, temporal consistency, physical realism, prompt adherence and sound. Use null for unreviewed criteria. Attach concrete observations and timestamps to defects. A contact sheet supports visual sampling but does not verify motion or sound.

Declare a best tested candidate only after playback/visual review and technical verification appropriate to the claim. A video and audio track decoding successfully does not establish that requested ambience, dialogue or silence is correct. If listening is unavailable, explicitly leave semantic audio verification open. If credits, authorization or access block a meaningful comparison, report that limit and keep the unresolved gate open.
