---
name: reels-motion
description: >-
  Create programmatic motion-graphics vertical videos for Instagram Reels, TikTok, and YouTube Shorts
  using Remotion (React/TypeScript) and FFmpeg. Use this skill whenever the user asks to create a Reel,
  animate text or visuals for a vertical video, build kinetic typography, add motion graphics or captions
  to short-form video, or render 9:16 social video clips.
---

# Reels Motion Graphics

Build broadcast-quality 9:16 vertical motion-graphics videos (Instagram Reels, TikTok, YouTube Shorts) programmatically with **Remotion** (React + TypeScript) and **FFmpeg**.

## Canvas & Platform Standards

Always default to these specifications unless the user requests otherwise:

- **Resolution:** `1080 × 1920` (9:16 vertical)
- **Frame rate:** `30` fps (use `60` fps for fast kinetic typography or UI demos)
- **Codec / Delivery:** MP4 (`H.264`, `yuv420p`, `AAC 48kHz`, `-movflags +faststart`)
- **UI Safe Zones (keep key text/CTAs inside):**
  - Top margin: `>= 220px`
  - Bottom margin: `>= 340px` (avoids caption & audio bar overlay)
  - Right margin: `>= 140px` (avoids like/comment/share icons)
  - Left margin: `>= 80px`

## Choosing the Engine

- **Use Remotion** for original motion graphics, kinetic typography, animated UI/product showcases, data callouts, slide-style carousels turned into Reels, and animated word-by-word captions.
- **Use FFmpeg** for fast edits on existing footage or images: Ken Burns pan/zoom motion, beat-synced cuts, speed ramps, cropping 16:9 → 9:16, audio ducking/mixing, and final compression.
- **Combine both** when overlaying Remotion motion graphics or animated captions onto recorded footage.

## Workflow

### 1. Check Prerequisites
Verify required tools before scaffolding:
- For Remotion: `node -v` (Node.js 18+ required). If missing on Windows: `winget install OpenJS.NodeJS.LTS`.
- For FFmpeg: `ffmpeg -version`. If missing on Windows: `winget install Gyan.FFmpeg`.

### 2. Storyboard & Beat Sheet
Before writing code, break the Reel into timed visual beats (target 15–45 seconds unless specified):
1. **0–2.5s Hook:** Immediate motion on frame 0 (no slow fade-in from black). Bold headline + visual punch.
2. **2.5–20s Body Beats:** New visual state, camera move, or kinetic text beat every 2–3 seconds to maintain retention.
3. **Final 2–4s CTA / Loop:** Clean end card or seamless visual loop back to frame 0.

### 3. Motion Design Rules
- **Never use linear easing** for UI/text entrances. Use Remotion `spring()` (e.g., `damping: 14, stiffness: 180, mass: 0.8`) or smooth cubic-bezier easing (`Easing.bezier(0.22, 1, 0.36, 1)`).
- **Avoid raw unstyled `#000000` backgrounds.** Use rich dark gradients, subtle animated mesh/grid textures, or high-contrast editorial palettes.
- **Hierarchy & Readability:** Max 4–6 words per kinetic beat; heavy display font (`72–110px`), tight line height (`1.05–1.15`), high contrast (`>= 7:1`), subtle drop shadow or pill backdrop over video.
- **Overlap transitions:** Use `<TransitionSeries>` or 6–10 frame overlaps so scenes flow continuously without dead air.

### 4. Build the Composition
- For Remotion projects, read [Remotion Patterns](./references/remotion-patterns.md) for project setup, spring/interpolate recipes, kinetic captions, and render commands.
- For FFmpeg-only motion (Ken Burns zoom/pan, crop to 9:16, audio mix), use the recipes in [Remotion & FFmpeg Patterns](./references/remotion-patterns.md#ffmpeg-recipes).

### 5. Preview, Render & Validate
1. Preview interactively in Remotion Studio (`npx remotion studio`) or render a low-res draft first (`--scale=0.5`).
2. Render final MP4:
   ```bash
   npx remotion render src/index.ts ReelMain out/reel.mp4 --codec=h264 --pixel-format=yuv420p
   ```
3. Validate the output with `ffprobe` (or check file metadata):
   - Confirm resolution is `1080x1920`, `yuv420p`, expected duration, and non-zero audio stream (if audio was requested).
   - Render 2–3 key still frames (`npx remotion still ... --frame=15`) and inspect them to verify safe zones and typography alignment.
