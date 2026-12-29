---
name: three-d-series
description: "Create @ThreeDSeries-style 3D engineering & mechanical cutaway explainer videos ('How [Machine/System] Works' — electric trains, airbags, induction heaters, jet engines, engines, electronics, infrastructure) in 16:9 YouTube or 9:16 vertical Shorts/Reels format. Supports both fast code-rendered Three.js/WebGL cutaways and photoreal Blender (bpy/Cycles/EEVEE) hard-surface cutaway renders, featuring transparent X-ray housings, exploded views, glowing current/fluid/heat flow paths, clean 3D leader-line callouts, and smooth orbital camera dives. Use when the user asks for a Three D Series style video, @ThreeDSeries, 3D mechanical cutaway, exploded-view engineering explainer, or 'how X works' 3D animation."
---

# Three D Series (`@ThreeDSeries`) — 3D Mechanical Cutaway Explainers

Build crisp, authoritative 3D engineering & "How It Works" explainer videos inspired by **`@ThreeDSeries`** (and Jared Owen / Animagraffs) — pairing clean studio-lit 3D assemblies, transparent X-ray housings, exploded views, animated internal mechanisms, and glowing flow paths with clear step-by-step narration.

## 1. Visual Identity & Engineering Aesthetic

- **Studio Environment:** Clean, uncluttered neutral-dark technical studio (`#0F172A`–`#1E293B` radial sweep) or bright clean lab cyclorama (`#E2E8F0`–`#F8FAFC`) with soft three-point studio lighting + crisp rim light to separate metallic edges.
- **Materials & Cutaways:**
  - **Brushed Metals & Plastics:** Realistic PBR materials — brushed aluminum, copper windings (`#D97706`), dark anodized steel (`#1F2937`), matte industrial polymers, and clear acrylic/glass housings (`opacity: 0.18–0.32`, fresnel rim).
  - **X-Ray / Section Cuts:** Smoothly fade outer shells to transparent or slice along a clean clipping plane (`localClippingEnabled` in Three.js or Boolean cutaway modifier in Blender) to expose internal gears, pistons, coils, or PCBs.
  - **Functional Color-Coding (Emissive Flow Paths):**
    - **Electric Current / Signals:** Glowing cyan (`#06B6D4`) or electric gold (`#FACC15`) animated dashes/pulses along wires and coils.
    - **Heat / Combustion / High Pressure:** Emissive orange-red (`#F97316` → `#EF4444`) gradients and particle plumes.
    - **Airflow / Cooling / Intake:** Crisp translucent sky-blue (`#38BDF8`) streamlines and chevrons.
    - **Active Highlighted Component:** Soft emissive rim-glow pulse when the narrator names a specific part.
- **3D Callouts & Leader Lines:**
  - Crisp thin `1.5–2 px` white/cyan leader lines anchored to 3D component screen coordinates with a small target dot + clean geometric sans-serif label (`Inter` / `Space Grotesk` / `JetBrains Mono`) and subtle dark pill backdrop.
  - Max 1–3 labels on screen at once — never clutter the mechanism.

## 2. Narrative & Technical Breakdown Structure

Write clearly, logically, and visually (`~150–170 WPM`) — every sentence explains a physical cause-and-effect link you can *see* moving.

1. **Hero Hook (0–6 s):** Open on the complete, studio-lit 3D object rotating smoothly, immediately posing the mystery (`"How does an induction cooktop boil water while staying cool to the touch?"`) before diving straight inside the shell.
2. **Outer-to-Inner Reveal (6–25%):** Fade the casing to X-ray glass or explode the assembly into its 3–5 core subsystems, labeling each one cleanly as it separates.
3. **Step-by-Step Mechanism Chain (25–80%):** Follow the energy/signal/fluid path in exact physical sequence (`Input → Conversion → Actuation → Output`). Slow down time (`0.1×` slow-motion) for millisecond events (e.g., airbag ignition, spark, switching).
4. **Full-Speed Assembly & Payoff (80–100%):** Snap the housing back together at real-world speed, show the complete system working in context, and close on one crisp takeaway.

## 3. Camera, Motion & Transitions

- **Continuous Orbital & Dive Camera (Primary):** Smooth eased camera orbits (`power2.inOut`), macro push-ins into internal chambers, and pull-backs to show system context — zero jarring whip-cuts.
- **Mechanically Accurate Motion:**
  - Interlocking gears rotate at exact inverse tooth-count ratios.
  - Pistons, linkages, and cams follow deterministic trigonometric kinematics (no floating or intersecting parts).
  - Exploded views translate parts cleanly along their true assembly axis (`±X`, `±Y`, or `±Z`).
- **Beat Cadence:** A visible mechanical state change, cutaway reveal, camera move, or callout highlight every **2.0–3.5 seconds**.

## 4. Dual Render Engines (Choose Per Project)

### Route A — Fast Code-First Engine: Three.js + GSAP + FFmpeg (Default for rapid Shorts/Reels)
- Build parametric mechanical parts in modular **Three.js** (`ExtrudeGeometry`, `LatheGeometry`, `TubeGeometry`, `MeshStandardMaterial` / `MeshPhysicalMaterial`, clipping planes, instanced particles).
- Drive every frame deterministically from `t` (frame index / `fps`), capture PNG frames via headless Playwright/Chromium, and encode with FFmpeg.
- Best for: fast iteration, 9:16 vertical Shorts (`1080×1920`, `30 fps`), clean glowing schematics, and rapid multi-video output.

### Route B — Cinema PBR Engine: Blender (`bpy` / Blender MCP + Cycles/EEVEE)
- Use when photoreal brushed steel, beveled hard-surface cad-grade meshes, glass refraction, and realistic studio HDRI reflections are the hero.
- Combine with installed `blender-hardsurface-modeling`, `blender-pbr-materials`, `blender-animation`, and `blender-lighting-lookdev` skills (and the official Blender MCP server).
- Render headless (`blender -b scene.blend -P render.py` or EEVEE Next for fast 30 fps) and composite 2D callouts + audio via FFmpeg.

## 5. Audio, Sound Design & Final Master

- **Voiceover:** Calm, articulate, confident documentary/engineering narrator (`edge-tts`, Kokoro, ElevenLabs, or user VO). Trim silences `>250 ms` and align word timestamps.
- **SFX (~1 per 2–3 s):** Subtle mechanical clicks, hydraulic hisses, electric hums/zaps, soft UI pings on callout labels, gentle low whooshes on camera dives and exploded-view expansions.
- **Music:** Clean, modern, understated tech/ambient pulse mixed **-18 dB to -22 dB** below voiceover.
- **Final Master:** Normalize via FFmpeg `loudnorm` to **`-14.0 LUFS`** integrated, **`-1.5 dBTP`** max true peak (`1920×1080` 16:9 or `1080×1920` 9:16, `30 fps`, H.264 `.mp4`).

## 6. Verification Before Delivery

1. Inspect keyframe stills (exterior hero, X-ray cutaway, exploded view, macro detail) to verify **clean lighting, zero clipping/z-fighting, legible callout labels, and accurate part alignment**.
2. Verify audio sync and `-14 ± 0.5 LUFS` loudness before delivering the final `.mp4`.
