---
name: cgp-grey-essay
description: "Create minimalist CGP Grey-style stick-figure video essays (16:9 YouTube essays or 9:16 vertical Reels/Shorts) using crisp 2D vector stick figures, animated flowcharts, simplified maps, clean diagrams, deadpan analytical narration, and tight code-rendered motion graphics (HTML/SVG/GSAP + FFmpeg). Use when the user asks for a CGP Grey style video, stick-figure essay, minimalist diagram explainer, or structured educational video essay."
---

# CGP Grey Stick-Figure Essay

Build clean, high-retention, code-rendered stick-figure video essays inspired by **CGP Grey** — combining razor-sharp first-principles scripting, minimalist vector stick figures, animated diagrams/maps/flowcharts, and dry, authoritative pacing.

## 1. Visual Identity & Aesthetic Rules

- **Canvas:** Clean, de-cluttered high-contrast background:
  - *Classic Light Mode:* Crisp paper/off-white (`#F8FAFC` / `#F4F5F7`) with dark ink (`#111827`) strokes and typography.
  - *Dark Chapter Mode:* Deep slate/charcoal (`#0F172A` / `#141820`) with crisp white (`#F8FAFC`) strokes for dramatic pivots or technical deep-dives.
- **Stick-Figure Rig (Minimalist & Iconic):**
  - Uniform monoline stroke (`4–6 px` at 1080p, round caps/joins).
  - Simple circular head (filled white or neutral with clean outline), minimal expressive cues (glasses, tie, crown, hat, or simple eye/brow shifts — never cluttered anime/cartoon shading).
  - Distinct groups differentiated by **flat color coding** (e.g., Citizens in Slate `#475569`, Keys/Elites in Amber `#D97706`, Rulers in Crimson `#DC2626`, Systems/Rules in Cobalt `#2563EB`, Verified/Outcome in Emerald `#16A34A`).
- **Visual Grammar (Diagrams First):**
  - Every abstract claim immediately gets a concrete visual anchor: **flowcharts, org trees, Venn diagrams, simplified geopolitical/system maps, balance scales, counters, or grids of stick figures**.
  - Strictly **flat 2D vector** — no drop-shadow soup, no heavy gradients, no stock-photo clutter.
  - Generous whitespace so the viewer's eye locks onto the single active element.
- **Typography:** Clean geometric sans-serif (`Inter`, `Montserrat`, `Plus Jakarta Sans`, or `IBM Plex Sans`) — bold condensed headers for chapter cards, clean medium weight for diagram labels.

## 2. Essay Script Architecture

Write for the **ear**, not the page — short, punchy, rhythmically tight sentences (~155–175 WPM), analytical, slightly wry/deadpan, zero filler.

1. **Part I — The Trap / Misconception (0–15%):**
   - Open with an assumption everyone takes for granted, then immediately shatter it with a crisp paradox or contradiction.
   - Establish the central thesis in one clear visual frame.
2. **Part II — First-Principles Baseline (15–30%):**
   - Strip the topic down to its simplest possible model (e.g., 1 ruler + 3 keys, 2 voters + 1 map, 1 rule + 1 edge case).
   - Define terms visually before adding complexity.
3. **Part III — Escalating Mechanics (30–80%):**
   - Build 3–5 logical rungs. Each rung mutates or expands the *same* visual diagram so viewers track cause-and-effect effortlessly.
   - Use sharp rhetorical pivots (`"Which sounds simple... until..."`, `"Except there's a catch."`, `"Now scale that up."`).
4. **Part IV — The "So What?" & Bookend Callback (80–100%):**
   - Zoom back out to the real-world implication.
   - Visually and verbally call back to the opening stick-figure or diagram for a memorable punchline.

## 3. Motion, Pacing & Transitions

- **Visual Beat Cadence:** Trigger a purposeful visual change (node reveal, arrow draw, stick-figure swap, counter tick, or camera pan) every **1.5–3.0 seconds**, synced to spoken clauses.
- **Snappy Analytical Easing:** Use crisp `power3.out` / `expo.out` entrances and clean SVG `stroke-dashoffset` line draws — never floaty linear motion or childish rubber-hose bounce.
- **Transitions:**
  - **Spatial Pan / Zoom:** Slide across an infinite whiteboard canvas to connect related diagrams.
  - **Morph / Re-group:** Rearrange existing stick figures or diagram nodes into the next state instead of hard-cutting to unrelated scenes.
  - **Hard Beat Cut:** Instant dark/light chapter inversion on major thesis turns.

## 4. Technical Production Pipeline

- **Formats:**
  - **YouTube Essay (Default for essays):** `1920×1080` (16:9), `30 fps`, H.264 `.mp4`.
  - **Vertical Short / Reel:** `1080×1920` (9:16), `30 fps`, H.264 `.mp4` (keep action inside 80% title-safe zone; center-stack diagrams cleanly above lower-third captions).
- **Rendering Stack (Deterministic Code-First):**
  - Author scenes in modular **HTML + Inline SVG + GSAP** (or **HyperFrames** / **Remotion**) with deterministic timeline seeking (no `Date.now()`, unseeded `Math.random()`, or CSS infinite loops).
  - Animate `transform` (`x`, `y`, `scale`, `rotation`), `opacity`, and SVG `stroke-dashoffset` only.
- **Audio & Sound Design:**
  - **Narration:** Crisp, dry, close-mic conversational delivery (`edge-tts`, Kokoro, ElevenLabs, or user VO). Trim dead air >250 ms; align word timestamps before timing scenes.
  - **SFX (Subtle & Tactile):** Crisp pop/tick on node reveals, clean paper/chalk/whoosh on whiteboard slides, mechanical click on counters, subtle thud on thesis stamps (~1 SFX per beat, sitting cleanly under the voice).
  - **Underscore:** Minimal, understated rhythmic/ambient bed mixed **-18 dB to -22 dB** below voiceover (or pure dry voice + SFX for maximum CGP Grey authenticity).
  - **Final Master:** Normalize with FFmpeg `loudnorm` to **`-14.0 LUFS`** integrated, **`-1.5 dBTP`** max true peak.

## 5. Verification Before Delivery

1. Render keyframe stills at the busiest diagram beats and inspect them visually to confirm **zero text overlap, crisp contrast, and clean alignment**.
2. Verify audio sync against the rendered `.mp4` and check integrated loudness (`-14 ± 0.5 LUFS`).
3. Deliver the final `.mp4` along with the editable scene/script files in the project folder.
