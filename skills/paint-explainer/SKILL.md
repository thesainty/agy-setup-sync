---
name: paint-explainer
description: "Create @ThePaintExplainer-style MS Paint doodle explainer videos ('Every [X] Explained in [Y] Minutes', rapid-fire listicles, and comedic educational explainers) in 16:9 YouTube or 9:16 vertical Shorts/Reels format. Features intentionally crude MS Paint mouse-drawn line art, flat bucket-fill colors, deadpan rapid-fire narration, instant smash-cuts, comedic visual gags, and punchy SFX rendered deterministically via HTML/SVG/Canvas + FFmpeg. Use when the user asks for a Paint Explainer style video, @ThePaintExplainer, MS Paint explainer, 'Every X Explained', or goofy doodle explainer."
---

# The Paint Explainer (`@ThePaintExplainer`) Style

Build high-retention, comedic MS Paint-style explainer videos modeled on **`@ThePaintExplainer`** — pairing intentionally crude, charmingly rough mouse-drawn doodles with razor-fast deadpan narration, smash-cut timing, and relentless visual gags.

## 1. Visual Identity & MS Paint Aesthetic

- **Canvas:** Stark pure white (`#FFFFFF`) MS Paint canvas (with occasional instant smash-cuts to black `#0A0A0A` or tinted red `#7F1D1D` for cursed, dark, or dramatic punchlines).
- **Line Art (Crude, Mouse-Drawn Charm — NEVER Slick Corporate Vector):**
  - Slightly wobbly, hand-jittered black outlines (`3–5 px`, `#111111`, round caps) generated via deterministic perturbed polylines/paths so every shape feels drawn with a mouse in MS Paint.
  - **Flat Bucket-Fill Palette:** Classic bold MS Paint swatches — primary red (`#EF4444`), bright yellow (`#FACC15`), MS Paint blue (`#2563EB`), lime green (`#22C55E`), orange (`#F97316`), purple (`#9333EA`), and flat skin/gray fills. Zero glossy gradients or soft drop shadows.
- **Character & Prop Grammar:**
  - Simple round/blobby heads, tiny dot eyes, thick expressive eyebrows, stick/noodle limbs, and oversized goofy props (tiny crowns, badly drawn swords, flaming trash cans, scribbled globes, giant red arrows, crude `X` marks).
  - **2–3 Frame Line Boil:** Swap between 2–3 slightly jittered stroke variants at `6–8 fps` (deterministic by frame index) so even held drawings feel alive and hand-sketched.
- **Typography & Labels:**
  - Heavy bold sans-serif (`Arial Black`, `Impact`, `Montserrat Black`, or `Comic Neue Bold`) for loud chapter headers (`#1: ...`) and crude in-scene labels/arrows.
  - Optional tight 1–3 word punchy captions in the lower third (`75–82%` height) for 9:16 Shorts/Reels.

## 2. Script & Comedic Structure ("Every X Explained")

Write fast, dense, and deadpan (`~175–200 WPM`), packing a real fact AND a dry joke into every 10–25 second entry.

1. **Instant Cold Open (0–4 s):** Zero fluff intro — jump straight into the premise (`"Every [X] explained in [Y] minutes. Starting with..."`) with a doodle already slamming onto screen on frame 1.
2. **Rapid-Fire Entries (Main Body):**
   - Each entry opens with a **snappy title pop** (name + simple icon/number) and lasts **10–30 seconds** (for full 16:9 explainers) or **5–12 seconds** (for 9:16 Shorts).
   - **3-Beat Mini-Arc per Entry:**
     1. *Plain-English Definition* (crude literal doodle of the concept).
     2. *Absurd Example or Escalation* (stacking extra doodles, arrows, or panicked stick figures).
     3. *Dry Punchline / Twist* (deadpan zoom-in, sudden silence, or cursed red-tint gag) → instant smash-cut to the next item.
3. **Snappy Closer (Final 5%):** Escalate to the weirdest/most iconic final entry and end on a crisp deadpan button line.

## 3. Motion, Timing & Editing Rhythm

- **Hard Smash-Cuts Only:** Cut every **1.5–3.0 seconds** on spoken punchlines and clause boundaries. Never use slow cross-dissolves, fancy 3D wipes, or sluggish camera drifts.
- **Tactile Gag Motion:**
  - **Pop-In Slam:** Props/characters snap in over `60–100 ms` (`scale: 0.8 → 1.06 → 1.0`, `back.out` or crisp step).
  - **Panic Shake:** Rapid deterministic `±6–12 px` X/Y vibration on chaotic/cursed lines.
  - **Deadpan Zoom:** Instant step-zoom (`1.0× → 1.45× → 2.1×`) onto a character's blank dot-eye stare on a sarcastic beat.
  - **Additive Stacking:** Keep previous doodles on canvas while slapping new ones on top to build visual chaos before wiping clean for the next entry.

## 4. Technical Production Pipeline

- **Formats:**
  - **YouTube Explainer (Default):** `1920×1080` (16:9), `30 fps`, H.264 `.mp4`.
  - **Vertical Reel / Short:** `1080×1920` (9:16), `30 fps`, H.264 `.mp4` (keep action and labels inside the 80% safe zone).
- **Deterministic Code-First Render:**
  - Build scenes in **HTML5 Canvas / Inline SVG + GSAP** (or **HyperFrames** / **Remotion**) using seeded PRNG for consistent mouse-drawn wobble and deterministic frame-indexed boil.
  - Animate `transform` and `opacity` only; zero `Date.now()` or unseeded `Math.random()`.
- **Audio & Sound Design:**
  - **Voiceover:** Fast, dry, conversational delivery (`edge-tts` at `+8%` to `+14%`, Kokoro, ElevenLabs, or user VO). Trim silences `>150 ms` so there is zero dead air.
  - **SFX (~1 per 1.5–2 s):** Crisp pop on doodle spawns, ding on new entry titles, subtle scribble on arrows/underlines, low boom/thud on dark jokes, abrupt **0.3–0.5 s music drop-to-silence** on deadpan punchlines.
  - **BGM:** Light, upbeat, quirky loop mixed **-18 dB to -20 dB** below voiceover.
  - **Final Master:** Normalize via FFmpeg `loudnorm` to **`-14.0 LUFS`** integrated, **`-1.5 dBTP`** max true peak.

## 5. Verification Before Delivery

1. Render keyframe stills across multiple entries and inspect visually to confirm the drawings look **authentically rough/funny (not broken/overlapping text)** and readable at phone size.
2. Verify tight audio-to-gag sync and `-14 ± 0.5 LUFS` loudness before delivering the final `.mp4`.
