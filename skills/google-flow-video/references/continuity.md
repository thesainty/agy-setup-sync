# Character, object and scene continuity

Use for recurring subjects, human-object interaction, multi-shot scenes and meaning-driven films. Scale the checks to what the viewer must understand; an abstract montage may intentionally change space/time, while a continuous walk needs stronger continuity. Reference images constrain generation but do not guarantee identity or object permanence.

## Establish identity and allowed changes

Make one compact identity card per recurring subject. Pick visually observable anchors; keep the wording and reference assets stable across shots. Define only details relevant to the brief and visible framing. Do not invent required biographical traits from a historical name.

| Subject | Stable anchors to record | States that may change with an explained event |
| --- | --- | --- |
| Person | Face shape, apparent age/build, hair/beard, skin appearance, hat/headwear, clothing layers/colours/materials, shoes, accessories, relative height | Pose, expression, facing direction, wetness, dirt, removable clothing, visible side |
| Object/animal/vehicle | Count, silhouette, size relative to subject, material/colour, markings, parts, attachment/orientation, distinct identity | Position, holder, open/closed state, damage, wetness, contents, motion |
| Location | Landmarks, path/door/window layout, ground slope/material, spatial relationships, time/weather, main light direction | Camera viewpoint, weather progression, light intensity and subject position |

Avoid treating camera angle, perspective, motion blur or light-induced colour changes as identity drift. Conversely, a different face, robe material, shoe construction or missing object part is not excused by similar mood. For the poetry example, use the same scholar's visible facial/headwear anchors, a grass cape when 「蓑」 is depicted, recognizable grass footwear, and a bamboo staff with stable size and joints. Whether the cape is worn in another scene depends on the actual narrative; record the planned change rather than forcing every shot to have identical clothing.

## Track state before generating adjacent shots

Use a small ledger alongside the storyboard, in the local task record. Establish intended start/end states before paying for the next dependent shot. Keep asset IDs/reference mappings local, not embedded in reusable skill instructions.

| Shot / spoken line | References and stable anchors | Start state | Visible action / causal event | End state | Allowed transition to next shot |
| --- | --- | --- | --- | --- | --- |
| Walking in rain (poetry) | Same person, bamboo staff, grass cape | Walking screen-right, staff in right hand, cape wet | Slow steps; staff contacts path | Still moving right, staff lifted for next step | Closer view from the same side; no unexplained hand switch |
| After rain / sunshine | Same person and path landmarks | Wet clothes/path; rain easing | Clouds open; subject looks toward light | Rain stops; warm light, surfaces still wet | Time jump only if the brief/timeline makes it understandable |
| STEM / Lab Step 1 → Step 2 | Same optical bench / clear glass prism (or microscope slide, blue nitrile gloves, stainless tweezers) | Single narrow white beam enters left face of triangular glass prism in dark lab (or tweezers peel thin leaf epidermis onto dry slide) | Beam refracts inside glass and disperses from right face (or glass dropper places one water droplet, coverslip lowers at 45°) | Continuous spectrum projected onto matte screen right (or bubble-free wet mount resting on stage clips) | Same-camera `start_end_frames` state morph or 45° → macro `dissolve`; apparatus orientation and handedness must never flip |
| Language Dialogue Turn A → Turn B | Character A (`@Alex`, navy jacket, backpack, left of frame) & Character B (`@Lin`, beige cardigan, station concourse, right of frame) | Two-shot / OTS: Alex on screen-left looking screen-right toward Lin | Alex gestures toward transit map while asking question | Alex finishes speaking, holds attentive gaze screen-right | Reverse medium shot of Lin on screen-right looking **screen-left** (preserving 180-degree conversational axis; never both looking same screen edge) |

A prop may change hands or clothing may be removed, but show the action or provide a motivated edit/time jump. Do not insert a handoff or scene change that contradicts the source text. For a repeated line, reuse the correct semantic image while avoiding unintended back-to-back duplication or a reset in the action.

## Prompt the required interaction and continuity

Include the few identity anchors most likely to drift, a concrete start state, one principal action, contact/ownership constraints and a concrete end state. Specify screen direction when it matters. Describe the function of each supplied reference and reuse the accepted frame/character/ingredient through the available UI. Do not assume the selected reference persists after submission or that a character feature guarantees consistency.

Example motion brief, not a tested universal prompt:

> Continue from the supplied scholar reference in one continuous shot. Preserve his face, short beard, dark headwear, gray robe, woven brown straw cape and the same single bamboo staff. He walks slowly screen-right on the wet path. The staff stays in his right hand; its tip makes contact with the ground on each planted step and lifts naturally between steps. The cape retains its layered fibres, moves with his shoulders and remains visibly wet. End with him still walking right, with the staff raised for the next step. Maintain the supplied path geometry and overcast lighting.

If prompt constraints compete, simplify the shot or change framing before adding more instructions. A close-up can verify a prop but cannot prove a face stayed consistent outside the frame. Do not use a crop to claim an unseen required detail passed.

## Review within each clip

Use playback for motion plus frame sampling for detail. Inspect beginning, middle, end and moments of contact, occlusion, camera turn or pose change; add samples around any suspected defect. Record the actual coverage, not a claim of every-frame review from a contact sheet.

- Identity: no unexplained face, beard, hat, robe, shoe or accessory changes as the subject turns.
- Object persistence: count/size/shape/material/parts remain coherent; no duplication, disappearance, melting or teleportation, including after reappearing from behind a body/foreground object.
- Anatomy and contact: hands plausibly grip the object; joints and limbs support the pose; feet do not slide through planted steps; staff tips touch the ground; collision/occlusion respects depth.
- Motion and causality: speed/direction are continuous where intended; wind, garment movement, rain, splashes, reflections and shadows agree with the depicted action.
- Scene geometry: ground, walls, doors, mountains and paths remain stable as the camera moves; perspective changes are plausible.

## Review the assembled cuts and visual logic

Compare the outgoing shot's last relevant frame with the incoming shot's first relevant frame, then play across the cut at normal speed. Check the final delivered composition after crop, retiming, transitions and captions, not just the raw clips.

- Same person/object is recognizable across wide, medium and close views; relative scale and prop ownership remain plausible.
- Screen travel, gaze, camera side and spatial orientation support the action. If crossing the action axis intentionally, use a neutral/re-establishing view or another clear cue; do not mechanically prohibit every direction change.
- Match action phase: a planted foot or raised staff should not reset into an incompatible pose without a motivated cut. Avoid unintentional repetitive walking loops.
- Time/weather/light have an understandable progression. A rainy scene followed by sun can be appropriate, but instantly dry clothes/ground or contradictory shadows require review of the implied time jump.
- Causal order is intelligible: approach before arrival, possession before use, visible/intelligible transfer before a new holder, and reaction to the right event.
- Spoken meaning is supported: the rain cape is visible during the line that needs it, the footwear close-up matches the walking subject, and a metaphorical image is not presented as an unsupported historical fact. Silence/poetry-only intervals follow the timing contract.

## Record and repair defects

For each issue record shot IDs, timestamps or cut boundary, expected detail/state, observed contradiction, framing, review method and proposed smallest correction. Classify it as a required-detail failure, continuity/logic break or optional aesthetic issue. Prioritize identity/required props, impossible interactions and narrative contradictions over minor texture differences.

Use passed/failed/open/not-applicable per criterion with a reason. An occluded shoe is open for shoe inspection, not automatically failed or passed. An intentional time jump may pass narrative logic while skipping strict pose continuity. Keep technical decode, visual continuity and linguistic/audio checks separate.

Within the accepted scope and remaining budget: revise the reference if it already contains the defect; regenerate only the affected shot or adjacent shot pair when needed; simplify interaction; or use a motivated edit that preserves the source meaning. Verify both the corrected clip and its neighbours after replacement. Preserve accepted audio and other shots. Do not disguise a necessary missing feature with cropping, fades or an environmental insert.

## Behavioral checks for this guide

These are acceptance scenarios, not completed live generation tests:

1. A scholar changes beard/hat in the next close-up: detect cross-shot identity drift; retain accepted audio and revise the affected shot.
2. One staff becomes two after occlusion: classify object-persistence failure; review before/during/after occlusion, not only opening/end stills.
3. The staff changes hands without a visible transfer: flag the ownership/state break unless a motivated edit explains it.
4. A cape/shoe is correct in the still but turns into cloth/leather during motion: fail the required material, despite a correct reference.
5. A planted foot slides or a staff penetrates the ground: inspect temporal contact and physical logic in playback.
6. An intentional rain-to-sun time jump preserves a wet robe: permit the planned transition; check implied time and lighting instead of demanding identical weather.
7. A montage cuts direction intentionally: evaluate audience orientation and meaning, not an unconditional screen-direction rule.
8. A shoe is outside the crop: mark its detail unreviewed; do not infer correctness from the prompt or unseen reference.
