# Assets, scenes and custom tools

Observed 2026-09-30. Open the relevant live menu before following a route.

## Assets and organization

The project Add media menu exposed Upload, New collection, Create character and New scene. The asset picker supports project selection, search, sort, images, videos, voices, characters, avatars and uploads. Select the intended project before concluding that an asset is absent.

The image detail editor supports rename, asset info, favorite, share, trash, download, history, crop and a revision prompt. Asset info exposed generation date, Nano Banana 2 and 16:9 for the tested still. Its original JPEG was 1376×768: verify file properties rather than inferring exact dimensions from the ratio label.

The download menu offered 1K original and 2K upscaled. 4K was disabled with an upgrade link in the observed account. Only original download was executed. Upscaling can change cost or require a different plan; inspect the actual UI.

## Characters

Create character opened a dedicated page with a description composer, archetype examples, model selector, upload and Add from project. The UI described reuse for consistent videos. Character generation and cross-clip identity have not been tested. When used, define stable appearance/voice/personality, save the character, reference it through the available picker or tag, then verify consistency across actual outputs.

## Scenes

New scene created an empty timeline. Controls exposed aspect ratio, mute, playback, previous/next clip, looping, full screen, timeline zoom, Add clip, edit selected clip, favorite and export. Add clip offered project videos and uploads; it did not offer the generated still. Export was disabled for the empty scene. After adding the selected eight-second V06 from the project video picker, **下載場景** became enabled. The downloaded single-clip scene MP4 was byte-identical to the V06 original; verify the file even if export appears to be a direct copy.

For a real assembly, insert the selected ready videos in order, verify transitions/cuts and total duration, perform the requested edits, export, and check the resulting file. Do not substitute an empty scene for a finished film.

## Custom tools

Tools has My tools, Community and Templates. New opens a natural-language tool builder; the page stated creation currently costs no credits, while the builder warned that tool use can consume credits. Recheck both creation and execution costs.

State the input type, output, actual controls, expected errors and how to verify the tool. Keep the builder page open until generation finishes and a usable preview appears. Use Done when available, return to My tools and reopen the result to verify persistence. One observed build had an in-progress URL but later showed Not found and was absent from My tools after navigating away; the cause is unproven. An in-progress route alone is not a saved artifact.

The Film Compare Lab was tested with two ready project videos. Its two picker slots loaded V05 and V06 and displayed 1280×720 / 8.0 s for both; playback showed the videos side by side. Its manual notes field accepted Traditional Chinese. The **下載 JSON 評測報告** button was enabled and clicked, but no JSON file appeared in the observed Downloads folder, so report export is unverified. The shared playback button still displayed pause at the end of the eight-second timeline in the tested run. Do not claim this generated tool's report or full synchronization works until a resulting file and seek/play states are checked. It also offers a single set of ratings for the pair rather than separate A/B ratings; state which video any written score refers to.

## Template map (observed, not execution-tested)

| Purpose | Examples |
| --- | --- |
| Image creation/editing | Simple Sketch, Scene Explorer, Mockup, Image Editor, Shot Explorer, Mask Magic, Converge, Grid Architect |
| Video processing | Shader Effects, Type Overlays, pixelBento, Poster Designer, Video Sketch, Transition Machine, Weirdcore, Video Resizer, Stringout Creator, Video Granulator |
| Prompt/story development | Character X-Ray, Style Writer, Storyboard Studio, Prompt Tree, Story Sketch |
| Experiments | Frame Deconstructor, Blob Tracking, DepthWarp 4D, Webcam Set, Datamosh, 3D Model Visualizer, Scout360, Ribbit, Whisk, Pose Text, 3D Face Swap |

Explore a template relevant to the requested outcome; its catalog presence is not proof that its media output works. Camera, microphone, personal uploads and publication follow the active authorization requirements.
