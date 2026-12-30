---
name: storybook-veo-film
description: Use when creating a full-motion 3D painterly storybook short film with consistent characters, native Veo lip-sync via Google Flow, multi-voice dialogue/foley/score mixing, synced serif captions, and an animated calligraphic brand end card rendered to 1080p MP4 via HyperFrames.
---

# Storybook Veo Film Pipeline (Nano Banana + Google Flow + HyperFrames)

Complete, battle-tested production pipeline for building a **45–60s full-motion animated storybook short film** (`1920×1080` or `1080×1920`, `30fps`) with consistent character design, **native Google Flow (Veo) lip-sync**, hybrid Edge-TTS off-camera dialogue, foley SFX, warm musical underscore, millisecond-locked captions, and a calligraphic brand end card.

---

## Phase 1: Story Architecture & Visual Consistency Bible

Before generating any assets, lock these 4 decisions with the user:
1. **Story Structure:** Rule-of-Three escalation + emotional twist/reveal (e.g., 3 beats of 10–12s + 8–10s climax reveal + 4.5s brand outro ≈ 48–55s).
2. **Aspect Ratio:** `16:9` (`1920×1080` YouTube/FB) or `9:16` (`1080×1920` Reels/Shorts/TikTok).
3. **Brand End Card:** Title (e.g., *Puhon*), subtitle (e.g., *HEALER · FRIEND · LIGHT*), and motif (dove, sparkles, gold divider).
4. **Visual Consistency Bible:** Lock character age, hair, eye style, exact outfit/colors, held prop, architecture, color/lighting arc (e.g., cool twilight outside → growing golden-amber light inside → full warm backlight at reveal), and art style (*painterly 3D impasto storybook film, strictly no text or watermarks*).

Plan **camera grammar variety** across repeated beats so the film feels directed, never static:
- Wide establishing → tight hand/action close-up → crack/peeking close-up → expressive portrait → inside-out POV (e.g., keyhole) → high-angle wide → medium close-up → side profile with growing light → dramatic doorway light bloom → intimate eye-level two-shot.

---

## Phase 2: Project Scaffold & Consistent Keyframes (Nano Banana)

1. **Initialize HyperFrames workspace:**
   ```powershell
   node "C:\Users\user\.gemini\config\skills\hyperframes\scripts\plugin-cli.mjs" init <project-dir> --skip-skills --skill=hyperframes
   ```
   Create folders: `assets/scenes/`, `assets/clips/`, `assets/audio/raw/`, `scripts/`, `qa/`.

2. **Generate Master Reference Shots First (`image-generator`):**
   - Generate the establishing shot (`scene01`) and the climax hero two-shot (`scene12`) first.
   - Visually inspect both with `read_file` to lock face proportions, outfit, lighting, and impasto brush texture.

3. **Generate Remaining Scenes in Parallel:**
   - Pass the exact file paths of the approved master reference images into every subsequent `image-generator` call so character faces, clothing, door carvings, and palette stay identical across all 10–12 scenes.
   - Copy approved keyframes to `assets/scenes/scene01.jpg` … `sceneNN.jpg`.
   - Save all per-scene motion prompts in `MOTION_PROMPTS.md`.

---

## Phase 3: Full-Motion & Native Lip-Sync Animation in Google Flow (Veo)

### 3.1 Chrome Remote Debugging & Project Setup
1. Confirm **Google Chrome** is open with remote debugging enabled (`chrome://inspect/#remote-debugging` → enable + click **Allow**).
2. Delegate to the `browser` subagent to open `https://labs.google/fx/tools/flow`, verify Flow Pro credits (~24 credits/clip), and configure a new project:
   - Mode: **Video → Frames** (first-frame Image-to-Video)
   - Aspect ratio: `16:9` (or `9:16`), Outputs: `x1`
3. **5-Second User Upload Handoff:** Because Chrome DevTools blocks `upload_file` on arbitrary local paths, pause once Flow is configured and ask the user to drag-and-drop all `assets/scenes/scene*.jpg` files onto the Flow canvas, then reply **"uploaded"**.

### 3.2 Prompting Rules (Critical: Native Lip-Sync on First Pass!)
Split scenes into two categories **before** generating so you never waste credits re-generating talking shots:

- **A. Talking Shots (character's mouth/face is visible speaking):**
  - **ALWAYS use Veo's native lip-sync.** Put the exact spoken words in quotes inside the Flow prompt, specify a consistent voice timbre across every shot, and forbid background music:
    > *`Painterly 3D animated film portrait. The little 6-year-old boy breaks into a tender smile, blinking softly, and speaks warmly in an innocent, gentle, bright young child's voice with accurate lip sync: "My Healer. He mends my broken heart." Clean dialogue only, no background music. Keep exact painterly oil-brush art style, no text.`*
  - **Never** use generic *"speaks warmly"* and lay separate TTS over a visible talking face — Veo will animate its own mouth rhythm and drift out of sync.

- **B. Non-Face / Action / Off-Camera Shots** (walking, hand knocking, door creaking, wide high-angle):
  - Prompt pure physical & camera motion (*"lifts the brass ring knocker and knocks twice rhythmically"*, *"tall indigo doors slowly creak wider as golden sunbeams pour out"*).
  - Use Edge-TTS + foley SFX for any off-camera dialogue during these shots.

- **Safety-Filter Hygiene:** For child/family storybook characters, keep wording warm and wholesome — avoid words like *"intimate"* or ambiguous physical-contact phrasing that trigger Flow false positives. Always end with `Keep exact painterly oil-brush art style, no text.`

### 3.3 Batch Generation & Multi-Download Handling
- Queue clips via the **same** `browser` subagent (`send_message`), then download in strict sequential order (`scene01` → `sceneNN`) with ~3.5s spacing between clicks.
- **Chrome Multi-Download Guard:** Chrome blocks >2 automatic downloads per origin by default. If only 2 files land on disk, instruct the user to click the **blocked-download icon** in Chrome's address bar → **"Always allow `https://flow.google.com` to download multiple files"** → **Done**, then resume the browser subagent for the remaining clips.
- **Finding Downloaded Files Reliably:** Do not assume `C:\Users\user\Downloads`. Query Chrome's `History` SQLite DB (`downloads` table) or check `D:\Downloads` to locate the exact saved `.mp4` files, then copy/rename them cleanly into `assets/clips/` (`scene01.mp4`, `scene03_lip.mp4`, etc.).

---

## Phase 4: Hybrid Audio Mix & Millisecond Waveform Sync

See [references/lipsync-audio-mix.md](references/lipsync-audio-mix.md) for the exact Python pipeline.

1. **Off-Camera Dialogue (`edge-tts`):** Generate off-camera lines (e.g., `en-US-AnaNeural` for child, `en-US-AndrewMultilingualNeural` for warm male voice). Trim leading/trailing silence in **pure Python** (avoid stripped FFmpeg builds missing `silenceremove`/`afade`). Apply subtle 1-pole low-pass + ~28ms room echo for behind-the-door lines.
2. **Native Veo Lip-Sync Audio Extraction:**
   - For each `*_lip.mp4`, inspect its audio waveform energy to find the exact speech start (`media_start`) and speech end (`dur`), trimming dead lead-in frames.
   - Extract the exact `[media_start, media_start + dur]` slice via FFmpeg to 44.1kHz stereo WAV, soft-normalize peak to `~0.80`, and apply `70ms` linear edge fades to prevent clicks.
3. **Foley SFX & Musical Score:**
   - Layer grounded foley (cobblestone footsteps, 3 distinct wood-knock takes, latch click + heavy door creak).
   - Generate or mix a warm harmonic underscore (e.g., D-major piano → flute/strings swell at `climax_t`) ducked to `~0.30` gain beneath dialogue.
4. **Single Master Track + Timing Manifest:**
   - Mix all layers in Python into one clamped stereo buffer → encode `assets/audio/master_mix_lipsync.mp3` (`192k`).
   - Emit `assets/audio/lipsync_timings.json` containing every scene's `{ id, src, start, dur, mediaStart }` and every caption's `{ text, speaker, start, end }`.

---

## Phase 5: HyperFrames Compositing & 1080p Render

See [references/hyperframes-templates.md](references/hyperframes-templates.md) for the complete `index.html`, `story.html`, `captions.html`, and `outro.html` patterns.

Key non-negotiable HyperFrames rules:
- **Direct `<video>` children:** Place every `<video class="clip scene-vid" muted playsinline data-media-start="..." data-start="..." data-duration="...">` directly inside `#root` in `compositions/story.html` (never inside a timed wrapper). Match `data-media-start` **identically** to the `media_start` used in `build_lipsync_mix.py` so video frames stay locked to the extracted native audio!
- **Crossfades & Atmosphere:** Overlap adjacent clips by `0.22–0.50s` and animate `opacity` (`0 → 1`). Add a subtle radial vignette, a `mix-blend-mode: screen` golden light bloom at the climax reveal, and deterministic floating dust motes (never `Math.random()`).
- **Double-tween guard:** Pass `immediateRender: false` on any second `tl.fromTo()` targeting the same element (e.g., `#fade-black` fade-in at `0s` and fade-out at `storyEnd`).
- **Captions (`compositions/captions.html`):** Single sub-composition host with `data-track-kind="captions"`. Style speaker contrast (e.g., golden `#F5C451` vs. warm ivory italic `#FFF3D1`), keep within 80% title-safe (`bottom: 88px` for 16:9), and always end each cue with `tl.set(sel, { opacity: 0, visibility: "hidden" }, end)`.
- **Calligraphic Brand Outro (`compositions/outro.html`):** Staggered letter-by-letter reveal (`y`, `scale`, `rotation`, `opacity`), center-drawn gold rule (`scaleX: 0 → 1`), subtitle rise, rising golden sparkles, and soaring dove SVG.
- **Lint Before Rendering:** Always run `hyperframes check` and fix all warnings/errors (`0 lint errors`).

### Proven Windows 1080p Render Command
Always override Chrome and FFmpeg paths on Windows so HyperFrames avoids `chrome-headless-shell` GPU crashes and stripped FFmpeg filter builds:
```powershell
$env:HYPERFRAMES_BROWSER_PATH = "C:\Program Files\Google\Chrome\Application\chrome.exe"
$env:HYPERFRAMES_FFMPEG_PATH = "C:\Users\user\AppData\Local\CapCut\Apps\6.8.0.2722\ffmpeg.exe"
$env:HYPERFRAMES_FFPROBE_PATH = "C:\Users\user\Documents\Codex\2026-06-19\files-mentioned-by-the-user-marketing\outputs\handy-play-reel\node_modules\@remotion\compositor-win32-x64-msvc\ffprobe.exe"
node "C:\Users\user\.gemini\config\skills\hyperframes\scripts\plugin-cli.mjs" render --workers 3 -o <output-name>.mp4
```

---

## Phase 6: Final QA & Delivery

1. **Stream Check (`ffprobe`):** Verify `h264`, target resolution (`1920×1080` or `1080×1920`), `30fps`, `48kHz` stereo `aac`, and exact total duration.
2. **Visual Frame Inspection:** Extract 4–6 frames via FFmpeg (opening, mid-dialogue caption, golden bloom reveal, climax two-shot, animated brand outro) into `qa/` and inspect them with `read_file`.
3. **Deliver:** Share the clickable `.mp4` link, specs, and offer a `9:16` vertical Reels/Shorts cut or social caption options.
