---
name: fern-3d-noir
description: "Create Fern-style 16:9 3D noir investigative documentary videos (true crime, mysteries, disasters, espionage, corporate/historical deep-dives). Features stylized low-poly/matte clay-like 3D characters (faceless or minimal silhouettes), moody high-contrast noir lighting (volumetric fog, sodium streetlights, neon accents, dramatic shadows), evidence boards, 3D tactical maps, timeline reconstructions, slow cinematic dolly/drone camera moves, and suspenseful documentary narration via Three.js or Blender + FFmpeg. Use when the user asks for a Fern style documentary, 3D noir investigative video, or moody 3D mystery explainer."
---

# Fern — 3D Noir Investigative Documentary (`16:9`)

Build gripping, cinematic (`1920×1080`, `30 fps`) 3D noir investigative documentaries modeled on **`Fern`** — combining stylized matte 3D reconstructions, moody chiaroscuro lighting, tactical maps/evidence overlays, and taut journalistic storytelling.

## 1. Visual Identity & Noir 3D Look
- **Color & Lighting:** Deep midnight charcoal (`#090D16`), cold steel-blue ambient shadows (`#1E293B`), volumetric fog/haze, and razor-sharp practical light pools — warm sodium-vapor streetlight amber (`#F59E0B`), forensic crimson (`#EF4444`), or cold monitor cyan (`#06B6D4`).
- **Stylized 3D Characters:** Clean, matte, faceless/minimalist clay-like or stylized low-poly human figures (dark coats, hats, silhouettes) — keeps the focus on mood and reconstruction without uncanny-valley realism.
- **Investigative Motion Graphics:**
  - 3D dark-mode satellite/topographic maps with glowing dashed route lines, timestamped pins (`02:14 AM`), and pulsing red target rings.
  - Floating glassmorphic evidence cards, redacted document highlights, radar/sonar sweeps, and clean monospace timestamps (`JetBrains Mono` / `IBM Plex Mono`).
- **Film Texture:** Subtle dark vignette, fine 35mm film grain (`3–5%`), and shallow depth-of-field bokeh on distant lights.

## 2. Investigative Narrative Arc
- **0–15 s Cold Open:** Drop directly into the mystery's pivotal moment (a dark highway, an empty radar screen, a vanished ship) with a chilling date, time, and unanswered question.
- **Act I — The Setup:** Reconstruct the ordinary baseline on a 3D map/timeline before things go wrong.
- **Act II — Escalating Clues & Anomalies:** Layer evidence cards, witness paths, and 3D room/vehicle reconstructions; use deliberate pauses (`0.5–1.0 s`) to let revelations land.
- **Act III — The Reveal / Unanswered Question:** Pull back from the micro-clue to the chilling macro truth.

## 3. Camera, Render Pipeline & Audio
- **Camera:** Slow, deliberate cinematic dollies, low-angle noir push-ins, overhead drone sweeps over 3D terrain, and crisp match-cuts from a 3D scene onto a glowing monitor/map.
- **Engines:** **Three.js** (volumetric fog, `SpotLight` cones, matte `MeshStandardMaterial`, post-processing bloom/vignette) or **Blender** (EEVEE Next / Cycles volumetric lighting) rendered deterministically and encoded via FFmpeg.
- **Audio:** Calm, measured, slightly gravitas documentary narrator (`~140–155 WPM`), tense dark ambient drone / minimalist pulse (`-18 dB`), subtle forensic SFX (distant rain, radio static, muted bass booms, typewriter/timestamp ticks), mastered to **`-14.0 LUFS` / `-1.5 dBTP`**.
