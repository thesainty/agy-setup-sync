---
name: google-flow-animation
description: Create full-motion animated short films using Nano Banana consistent painterly keyframes, Google Flow (Veo) Image-to-Video via the browser subagent, Edge-TTS multi-voice audio + foley SFX + score, and HyperFrames 1080p compositing with synced captions and an animated brand end card. Use when the user asks to create an animated film, storybook short, or moving character video with Google Flow.
---

# Google Flow Animation Pipeline

End-to-end production workflow for turning an idea or reference video into a **full-motion animated short film** using **Nano Banana** (consistent character keyframes), **Google Flow / Veo** (true moving character & camera animation via the `browser` subagent), **Edge-TTS + Foley SFX + Score**, and **HyperFrames** (editing, synced captions, light effects, animated end card, and 1080p MP4 render).

---

## 1. Storyboard & Visual Consistency Bible

Before generating any media, confirm with the user:
1. **Concept & Script:** Beat-by-beat script (e.g., Rule-of-Three + emotional twist, ~45–60s).
2. **Aspect Ratio:** `16:9` (YouTube, 1920×1080) or `9:16` (Reels/TikTok/Shorts, 1080×1920).
3. **End Card Brand:** Title + subtitle (e.g., **Puhon** / *HEALER · FRIEND · LIGHT*).

Lock a **Visual Consistency Bible** (character age, hair, outfit, props, setting architecture, color palette, lighting arc, and art style — e.g., painterly 3D impasto storybook style, strictly no text or watermarks).

---

## 2. Generate Consistent Keyframes (Nano Banana)

1. Initialize the HyperFrames project folder:
   ```powershell
   node "C:\Users\user\.gemini\config\skills\hyperframes\scripts\plugin-cli.mjs" init <project-dir> --skip-skills --skill=hyperframes
   ```
2. **Master Reference First:** Launch 1–2 `image-generator` subagents for the hero establishing shot (`scene01`) and primary character close-up/two-shot (`scene12`). Visually inspect them with `read_file`.
3. **Remaining Scenes in Parallel:** Pass the exact file paths of the master reference images into every subsequent `image-generator` prompt so character faces, clothing, doors, and lighting stay rock-solid consistent across all shots.
4. Copy all approved keyframes into `<project-dir>/assets/scenes/scene01.jpg` … `sceneNN.jpg`.

---

## 3. Animate Scenes in Google Flow (Veo) via Browser Subagent

### Pre-flight & Chrome Setup
- Ensure **Google Chrome** is open with remote debugging enabled (`chrome://inspect/#remote-debugging` → enable + click **Allow** if prompted).
- Invoke the `browser` subagent to open `https://labs.google/fx/tools/flow`, verify the user's Google Flow account & credits, and configure a new project:
  - Mode: **Video → Frames** (first-frame Image-to-Video)
  - Aspect ratio: `16:9` (or `9:16`), Count: `x1`

### Uploading Keyframes (5-Second User Handoff)
- Chrome DevTools' `upload_file` tool is sandboxed against arbitrary local paths. Pause once Flow is configured and ask the user to drag-and-drop all `assets/scenes/scene*.jpg` files onto the open Flow canvas, then reply **"uploaded"**.

### Generating & Prompting Rules (Native Lip-Sync!)
- Resume the **same** `browser` subagent via `send_message` with all exact per-scene motion prompts.
- **Native Veo Lip-Sync (Critical for Talking Shots!):** For any shot where a character's face/mouth is visible speaking, **put the exact spoken words in quotes** inside the Google Flow prompt with a consistent voice description (e.g., *"speaks warmly in an innocent, gentle, bright young child's voice with accurate lip sync: 'My Healer. He mends my broken heart.'"*) and include **`Clean dialogue only, no background music`**. Never use generic *"speaks warmly"* with a separate TTS track over a visible face — Veo will move the lips to its own timing and drift out of sync!
- **Off-Camera Shots:** Only use separate `edge-tts` lines on non-face / wide / hand-closeup shots (or generate those natively too).
- **Safety-Filter Hygiene:** For family/child storybook characters, keep motion prompts warm and wholesome — avoid words like *"intimate"* or ambiguous physical-contact phrasing so Flow's safety filter does not false-positive. Always end prompts with `Keep exact painterly art style, no text.`
- Generate all scenes in parallel batches where Flow allows, then download them in **strict sequential order** (`scene01` → `sceneNN`) with a ~3.5s pause between clicks.

### Multi-File Download Handling
- Chrome blocks >2 consecutive automatic downloads per origin by default. If only 2 files appear on disk, ask the user to click the **blocked-download icon** in Chrome's address bar on `flow.google.com` → **"Always allow `https://flow.google.com` to download multiple files"** → **Done**, then resume the browser subagent to download the remaining clips.
- **Locate Downloads Reliably:** Don't assume `C:\Users\user\Downloads` — check Chrome's `History` SQLite DB (`downloads` table across Chrome profiles) or `D:\Downloads` to find the exact download folder.
- Copy and rename the unique `.mp4` clips 1-to-1 into `<project-dir>/assets/clips/scene01.mp4` … `sceneNN.mp4`.

---

## 4. Multi-Voice Dialogue, Foley SFX & Musical Score

Use a Python script (`<project-dir>/scripts/generate_audio.py`) to produce deterministic, millisecond-timed audio:
- **Neural Voices (`edge-tts`):** Pair distinct voices (e.g., `en-US-AnaNeural` for a young child, `en-US-AndrewMultilingualNeural` for a warm male narrator/character).
- **Pure-Python WAV Trim & Acoustic EQ:** Trim leading/trailing silence in Python (never rely on stripped FFmpeg filters like `silenceremove` or `afade`). Apply subtle 1-pole low-pass + ~28ms room echo for behind-the-door lines, opening up clean when the door opens.
- **Foley SFX & Underscore:** Synthesize or source grounded foley (footsteps, varied wood knocks, latch click, door creak) + warm harmonic piano/strings bed ducked gently under voice (`~0.34` gain).
- **Single Master Track:** Pre-mix dialogue + SFX + music in Python into `<project-dir>/assets/audio/master_mix.mp3` and write exact scene & line timestamps to `<project-dir>/assets/audio/timings.json`.

---

## 5. HyperFrames Composition & 1080p Render

Follow all HyperFrames contract rules (`hyperframes` skill):
1. **`index.html`:** Declares editable variables (`brandTitle`, `captionColor`), mounts `story`, `outro`, and `captions` sub-compositions, and places `<audio id="master-audio" class="clip" src="assets/audio/master_mix.mp3" ...>` on its own lane.
2. **`compositions/story.html`:**
   - Place every `<video class="clip scene-vid" src="assets/clips/sceneXX.mp4" muted playsinline data-start="..." data-duration="..." style="z-index: ...">` directly inside `#root` (never nest `<video>` inside a timed wrapper).
   - Animate `opacity` for smooth crossfades (`0.22–0.55s`), add subtle vignette, golden light bloom (`mix-blend-mode: screen`), and deterministic floating dust motes (no `Math.random()`).
   - Use `immediateRender: false` on any second `tl.fromTo()` targeting the same element (such as `#fade-black`).
3. **`compositions/captions.html`:**
   - One sub-composition host with `data-track-kind="captions"`.
   - Sync every 1–4 word caption group to `timings.json`; end each group with `tl.set(sel, { opacity: 0, visibility: "hidden" }, end)`.
   - Use bundled serif faces (`Playfair Display`, `EB Garamond`) inside the 80% title-safe zone (`bottom: 88px` for 16:9).
4. **`compositions/outro.html`:**
   - Letter-by-letter staggered calligraphic reveal of the brand title (e.g. **Puhon**), center-drawn golden rule, subtitle, rising golden sparkles, and soaring dove SVG.

### Windows Render Command (Proven Reliable)
Always point HyperFrames to installed Chrome (avoids `chrome-headless-shell` GPU crashes) and a full FFmpeg build that includes `pcm_f32le` and `setparams`:
```powershell
$env:HYPERFRAMES_BROWSER_PATH = "C:\Program Files\Google\Chrome\Application\chrome.exe"
$env:HYPERFRAMES_FFMPEG_PATH = "C:\Users\user\AppData\Local\CapCut\Apps\6.8.0.2722\ffmpeg.exe"
$env:HYPERFRAMES_FFPROBE_PATH = "C:\Users\user\Documents\Codex\2026-06-19\files-mentioned-by-the-user-marketing\outputs\handy-play-reel\node_modules\@remotion\compositor-win32-x64-msvc\ffprobe.exe"
node "C:\Users\user\.gemini\config\skills\hyperframes\scripts\plugin-cli.mjs" render --workers 3 -o <output-name>.mp4
```

---

## 6. Visual & Stream Verification (Before Delivery)

1. Run `ffprobe` on the rendered `.mp4` to confirm `h264`, target resolution (`1920×1080` or `1080×1920`), `30fps`, `aac` stereo audio, and exact duration.
2. Extract 3–4 QA frames across key scenes (opening, mid-caption, climax, and animated end card) and inspect them with `read_file` before handing the final video to the user.
