---
name: minutephysics
description: "Create @MinutePhysics-style hand-drawn whiteboard/sketchpad science explainer videos (16:9 YouTube or 9:16 vertical Shorts/Reels). Features textured white sketchpad paper, real-time time-lapse black sharpie/marker stroke reveals, restrained 2-3 color highlighter accents (red/blue/gold/green), hand-lettered equations and force vectors, stick-figure physics doodles, continuous sketchbook panning, and crisp conversational narration rendered deterministically via HTML/SVG/GSAP + FFmpeg. Use when the user asks for a MinutePhysics style video, @MinutePhysics explainer, time-lapse whiteboard science sketch, or hand-drawn physics explainer."
---

# MinutePhysics (`@MinutePhysics`) Explainer Style

Build crisp, high-clarity, hand-drawn science & math explainer videos inspired by **`@MinutePhysics`** — combining time-lapse black-ink marker sketching on textured white paper, restrained highlighter color-coding, live-drawn equations/vectors, and tight, intuitive first-principles storytelling.

## 1. Visual Identity & Sketchpad Aesthetic

- **Canvas:** Warm white / cream sketchpad paper (`#FAF9F6` or `#FFFFFF`) with a subtle, low-opacity paper-grain texture — never sterile pure digital flat white or dark neon gradients.
- **Time-Lapse Marker Strokes:**
  - Crisp black felt-tip ink (`#18181B`, `2.5–4 px`, round caps/joins) with subtle organic hand-drawn wobble (seeded deterministic path perturbation — never rigid geometric CAD lines).
  - **Progressive Draw-On:** Every figure, arrow, graph, and equation draws itself onto the paper in real time via SVG `stroke-dashoffset` animation synced to the exact spoken phrase (like a sped-up overhead sharpie time-lapse).
  - **Minimal Cross-Hatching:** Use quick diagonal marker hatch lines for shadows, solid surfaces, or ground planes instead of heavy solid fills.
- **Restrained Highlighter Palette (Max 2–3 Colors per Scene):**
  - **85% Black Ink (`#18181B`):** Stick figures, outlines, axes, text, and equations.
  - **Crimson Red (`#DC2626`):** Forces, vectors, velocity/acceleration arrows, warnings, key variables.
  - **Cobalt Blue (`#2563EB`):** Waves, fields, water/rain, cold/motion trails, secondary systems.
  - **Solar Gold / Yellow (`#EAB308`):** Photons, light rays, energy, sparks, highlights.
  - **Forest Green (`#16A34A`):** Matter, earth/grass, positive outcomes, checked results.
- **Typography & Equations:**
  - Clean hand-lettered marker font (`Caveat`, `Patrick Hand`, `Kalam`, or hand-drawn SVG glyphs) for labels, annotations, and equations ($E = mc^2$, $F = ma$, $\lambda$, $\Delta t$).
  - Underline or circle key terms with a quick hand-drawn red/gold loop on vocal emphasis.

## 2. Script & Narrative Formula

Write tightly, clearly, and enthusiastically (`~165–185 WPM`) — make complex physics/math feel effortlessly obvious.

1. **Direct Question Hook (0–5 s):** Open straight on a deceptively simple, curiosity-sparking question (`"Why is the night sky dark?"`, `"Is it better to walk or run in the rain?"`, `"What is fire, really?"`) while the title/central doodle sketches on frame 1.
2. **Everyday Intuition (5–25%):** Ground the problem with a relatable stick-figure scenario (a person in rain, a cat in a box, a ball on a ramp, two rockets).
3. **Visual Proof & Mechanism (25–75%):** Layer in force arrows, waves, light rays, or simple equations directly onto the sketch. Bust the common misconception explicitly (`"You might think... but actually..."`).
4. **Aha! Synthesis & Payoff (75–100%):** Zoom out or pan to reveal how the simple rule explains the bigger phenomenon, closing on a crisp, memorable one-liner.

## 3. Motion, Camera & Whiteboard Continuity

- **Infinite Sketchbook Panning (Primary Transition):** Instead of jarring hard cuts, smoothly pan/scroll (`power2.inOut`, `0.5–0.8 s`) across the paper to fresh blank space while keeping previous diagrams anchored in spatial memory.
- **Live Erasing / Redrawing:** When modifying an equation or correcting a misconception, cross it out with a quick red marker slash or wipe it cleanly before sketching the corrected version.
- **Subtle 2-Frame Sketch Boil (Optional):** Very light organic jitter (`6 fps`) on active moving elements (waving light rays, falling rain, orbiting planets) while static sketches stay crisp and anchored on the paper.
- **Beat Cadence:** A new stroke, arrow, label, or underline draws every **1.0–2.5 seconds**, tightly choreographed to spoken words.

## 4. Technical Production Pipeline

- **Formats:**
  - **YouTube Explainer:** `1920×1080` (16:9), `30 fps`, H.264 `.mp4` (`60–240 s`).
  - **Vertical Short / Reel:** `1080×1920` (9:16), `30 fps`, H.264 `.mp4` (`45–90 s`, keep sketches inside 80% safe zone above lower-third captions).
- **Deterministic Code-First Render:**
  - Author scenes in **HTML + Inline SVG + GSAP** (or **HyperFrames** / **Remotion**) using `stroke-dasharray` / `stroke-dashoffset` draw-on animations and seeded PRNG for consistent organic marker wobble.
  - Animate `transform`, `opacity`, and `stroke-dashoffset` only; zero `Date.now()` or unseeded `Math.random()`.
- **Audio & Sound Design:**
  - **Voiceover:** Warm, articulate, brisk conversational delivery (`edge-tts`, Kokoro, ElevenLabs, or user VO). Trim pauses `>200 ms` and align word timestamps before timing stroke draws.
  - **SFX:** Very subtle, tactile **felt-tip marker scratch/scribble** on major sketch reveals, light pen-tap on bullet points, soft swoosh on sketchbook pans — mixed gently under the narration.
  - **Music:** Optional light, minimal acoustic/plucked or clean chime underscore mixed **-20 dB to -24 dB** under voiceover (or classic pure dry narration + subtle foley).
  - **Final Master:** Normalize via FFmpeg `loudnorm` to **`-14.0 LUFS`** integrated, **`-1.5 dBTP`** max true peak.

## 5. Verification Before Delivery

1. Render keyframe stills at the end of each major sketch beat to confirm **zero overlapping handwritten labels, legible equations, and clean paper contrast**.
2. Verify stroke draw-on timing matches the narration and check final audio loudness (`-14 ± 0.5 LUFS`) before delivering the `.mp4`.
