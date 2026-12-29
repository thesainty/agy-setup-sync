---
name: zelva-25d-parallax
description: "Create ZelvaStudio-style 9:16 vertical 2.5D hand-drawn ink-wash parallax story videos. Features multi-plane atmospheric depth (foreground silhouettes, mid-ground illustrated characters/architecture, misty ink-wash skies), painterly parchment/sumi-ink textures, slow cinematic camera push-ins and parallax drifts, subtle floating particles (ash, rain, embers, petals), poetic storytelling, and immersive ambient soundscapes rendered via HTML/CSS/WebGL/GSAP + FFmpeg. Use when the user asks for a ZelvaStudio style video, 2.5D ink-wash parallax story, painterly layered parallax reel, or atmospheric illustrated short."
---

# ZelvaStudio — 2.5D Hand-Drawn Ink-Wash Parallax (`9:16`)

Build evocative, deeply atmospheric vertical (`1080×1920`, `30 fps`) 2.5D illustrated story reels inspired by **`ZelvaStudio`** — turning layered hand-drawn ink-and-watercolor illustrations into breathing cinematic worlds through multi-plane parallax and subtle environmental animation.

## 1. Visual Identity & 2.5D Layering
- **Painterly Ink-Wash Palette:** Textured warm parchment/rice-paper highlights (`#F5EFE6`), deep sumi-ink charcoal shadows (`#14161A`), moody teal/slate atmospheric fog (`#263845`), and one emotional warm accent per scene (lantern amber `#F59E0B`, crimson cloak `#DC2626`, or moonlight cyan `#7DD3FC`).
- **4-to-5 Depth Planes (True 2.5D Parallax):**
  1. *Far Sky / Moon / Mist* (`0.15×` camera speed, soft atmospheric blur)
  2. *Distant Mountains / Ruins / Trees* (`0.35×` speed, muted contrast)
  3. *Hero Midground Subject / Character* (`1.0×` speed, razor-sharp ink linework + watercolor wash)
  4. *Foreground Framing Elements* (branches, lantern edge, grass silhouettes at `1.45×` speed, slight depth-of-field blur)
  5. *Ambient Particle Layer* (drifting mist, glowing embers, rain streaks, falling snow/petals)
- **Subtle Living Motion:** Never static slides — add gentle cloth/hair sway, flickering lantern glow, breathing mist drift, and subtle paper-grain overlay (`2–4%` opacity).

## 2. Storytelling & Pacing (`45–75 s`)
- **0–4 s Atmospheric Hook:** Open with a slow push-in through foreground silhouettes onto a striking ink-wash frame paired with a haunting or poetic opening line.
- **4–50 s Escalating Emotional Beats:** 6–10 distinct parallax tableaux (`4–7 s` each), shifting lighting mood (dusk → storm → lantern-lit revelation → dawn) to mirror the narrative arc.
- **Transitions:** Smooth slow cross-fades through ink-wash mist, foreground-wipe reveals (passing behind a tree trunk or pillar), or deliberate cut-on-breath pauses.
- **Captions:** Restrained, cinematic serif or clean light sans (`Cormorant Garamond` / `Inter Medium`), 2–4 words centered in the lower third (`78–83%`), warm ivory (`#FAF6F0`) with soft dark shadow — never loud cartoon pop-boxes.

## 3. Production Pipeline & Audio
- **Render Stack:** Layered PNG/SVG/WebGL planes driven by deterministic **HTML/CSS 3D `perspective` + GSAP** (or **Three.js** textured alpha planes) captured at `1080×1920`, `30 fps` and encoded via FFmpeg.
- **Audio:** Intimate, hushed storyteller narration (`~135–155 WPM`), rich environmental ambience (wind, distant thunder, crackling fire, rain, footsteps), sparse cinematic strings/piano underscore (`-16 dB` under voice), mastered to **`-14.0 LUFS` / `-1.5 dBTP`**.
