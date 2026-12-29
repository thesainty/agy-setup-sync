---
name: aimkid-rubber-hose
description: "Create aimkid-style 16:9 kinetic rubber-hose 2D cartoon animation videos (high-energy music-synced animations, expressive bouncy character shorts, retro-modern indie cartoon comedy). Features bold ink outlines, elastic rubber-hose noodle limbs, extreme squash-and-stretch, smear frames, snappy 12 fps 'on twos' animation timing, vibrant flat cel-shaded palettes, rhythmic beat-synced camera punches, and playful cartoon SFX rendered via HTML/SVG/Canvas/GSAP + FFmpeg. Use when the user asks for an aimkid style animation, kinetic rubber-hose 2D cartoon, bouncy beat-synced cartoon, or retro-modern indie 2D animation."
---

# aimkid — Kinetic Rubber-Hose 2D Cartoon Animation (`16:9`)

Build hyper-expressive, kinetic (`1920×1080`, `24/30 fps` animated "on twos" at `12 fps`) 2D rubber-hose cartoon animations inspired by **`aimkid`** — fusing classic 1930s noodle-limb elasticity with modern indie-cartoon color, explosive squash-and-stretch, smear frames, and tight musical/rhythmic sync.

## 1. Visual Identity & Rubber-Hose Craft
- **Bold Dynamic Linework:** Crisp, slightly tapered black ink outlines (`4–6 px`, `#111111`, round joins) with subtle 12 fps hand-drawn boil.
- **Elastic Rubber-Hose Rigging:**
  - Seamless bendable Bezier noodle arms and legs (no stiff sharp elbows/knees — smooth S-curves and C-curves driven by dynamic control points).
  - Pie-cut or huge expressive cartoon eyes, oversized gloved hands/boots, wild jaw-drops, and instant silhouette exaggeration.
- **Vibrant Retro-Modern Palette:** Saturated flat cel-shaded fills with high-contrast pop (electric coral `#FB7185`, sunshine yellow `#FACC15`, mint teal `#2DD4BF`, cobalt `#3B82F6`, warm cream `#FFFBEB`) and clean minimal graphic backgrounds that shift color on musical drops.
- **Kinetic Motion Tricks:**
  - **Extreme Squash & Stretch:** Anticipation squash (`scaleX: 1.35, scaleY: 0.68`) → launch stretch (`scaleX: 0.7, scaleY: 1.4`) → overshoot settle.
  - **Smear Frames & Multiples:** 1–2 frame directional motion-smear arcs or triple-limb echoes during fast swings/spins.
  - **Impact Frames:** 1-frame high-contrast black/white flash inversion on big hits or beat drops.

## 2. Beat-Synced Choreography & Pacing
- **Rhythmic Anchor:** Lock every major pose snap, jump, head-bob, and scene whip directly to the **music BPM grid or vocal stresses** (every `0.25–0.5 s` micro-bounce, every `2–4 s` big pose/camera shift).
- **Snappy Hold-and-Pop Timing:** Use stepped/snappy poses ("on twos" `12 fps`) with crisp holds on key attitudes and ultra-fast `2–3 frame` transitions between extremes — never mushy linear interpolation.
- **Camera Energy:** Rhythmic punch-ins on snare hits, whip-pans between gags, tilted Dutch angles on wild expressions, and brief screen-shake on impacts.

## 3. Production Pipeline & Audio
- **Render Stack:** Deterministic **HTML5 Canvas / Inline SVG + GSAP** (Bezier limb solver + stepped 12 fps frame quantization inside a `24/30 fps` container) encoded via FFmpeg.
- **Audio:** Upbeat, bouncy synth/funk/chiptune or indie track as the rhythmic backbone; layered classic cartoon foley (whip-cracks, boings, slide-whistles, pops, comic thuds) tightly synced to impact frames; optional zippy dialogue/narration; mastered to **`-14.0 LUFS` / `-1.5 dBTP`**.
