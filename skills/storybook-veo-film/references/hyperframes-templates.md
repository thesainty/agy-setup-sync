# HyperFrames Composition Templates (1080p Storybook Film)

Reference structure proven in `knock-knock-grace` (`1920×1080`, `30fps`, `0 lint errors`).

---

## 1. Root `index.html` Architecture
- Declare editable `data-composition-variables` on `<html>` (e.g., `brandTitle`, `captionColor`).
- Mount 3 sub-compositions + 1 pre-mixed master `<audio>` track:
  1. `story` (`data-track-index="0"`, `data-track-kind="graphics"`, `z-index: 1`)
  2. `outro` (`data-track-index="0"`, `data-track-kind="graphics"`, `z-index: 2`, overlapping `story` by `0.15s`)
  3. `captions` (`data-track-index="1"`, `data-track-kind="captions"`, `z-index: 3`)
  4. `master-audio` (`<audio class="clip" src="assets/audio/master_mix_lipsync.mp3" data-track-index="2" data-volume="1.0">`)

---

## 2. `compositions/story.html` (Moving Veo Clips + Crossfades + Light Bloom)
- Place every `<video>` directly inside `#root` (never wrap in a timed container).
- Alternate `data-track-index="0"` and `"1"` across overlapping cuts, with ascending `z-index`.
- Always set `muted playsinline` on `<video>` tags (audio comes from the single synchronized `master_mix_lipsync.mp3`).
- Set `data-media-start="<sec>"` on every trimmed `*_lip.mp4` clip to match `build_lipsync_mix.py` identically.

```html
<!-- Example overlapping cuts with trimmed native lip-sync -->
<video id="vid02" class="clip scene-vid" src="assets/clips/scene02.mp4" muted playsinline data-start="3.0" data-duration="3.2" data-track-index="1" style="z-index: 2"></video>
<video id="vid03" class="clip scene-vid" src="assets/clips/scene03_lip.mp4" muted playsinline data-media-start="1.0" data-start="5.95" data-duration="4.35" data-track-index="0" style="z-index: 3"></video>
```

- **Crossfades:** Animate `opacity: 0 → 1` over `0.22–0.50s` at each incoming clip's `data-start`.
- **Golden Light Bloom:** Full-canvas radial gradient with `mix-blend-mode: screen` (`z-index: 22`) swelling at `climaxStart` and dissolving onto the reveal two-shot.
- **Deterministic Dust Motes:** 6 fixed-position `.mote` divs animated with explicit `(dx, dy)` vectors (no `Math.random()`).
- **Fade-out Guard:** On `#fade-black`, use `immediateRender: false` on the closing `tl.fromTo(..., { opacity: 1 }, storyEnd - 0.85)` so it doesn't overwrite the opening fade-in at `t = 0`.

---

## 3. `compositions/captions.html` (Millisecond-Locked Serif Captions)
- Root container: `<div id="root" data-composition-id="captions" data-width="1920" data-height="1080" data-layout-allow-caption-zone>`
- Safe zone: `bottom: 88px; padding: 0 180px;` (16:9) or `bottom: 240px; padding: 0 80px;` (9:16).
- Speaker visual distinction: Primary character in warm gold (`#F5C451`, upright bold serif) vs. secondary/mentor voice in warm ivory italic (`#FFF3D1`).
- **Cue lifecycle (prevents ghost overlap):**
  ```js
  for (const [sel, start, end] of cues) {
    tl.set(sel, { visibility: "visible" }, start);
    tl.fromTo(sel, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.16, ease: "power2.out" }, start);
    tl.to(sel, { opacity: 0, y: -4, duration: 0.14, ease: "power2.in" }, end - 0.14);
    tl.set(sel, { opacity: 0, visibility: "hidden" }, end);
  }
  ```

---

## 4. `compositions/outro.html` (Animated Calligraphic Brand End Card)
- Midnight canvas (`#070a10`) + soft radial gold/blue ambient halo (`#outro-glow`).
- Split brand word into per-letter `<span class="puhon-letter">` elements staggered by `0.14s` (`opacity: 0 → 1`, `y: 28 → 0`, `scale: 0.88 → 1`, `rotation: -4 → 0`, `ease: "power3.out"`), followed by a gentle floating breath (`y: -4`, `sine.inOut`).
- Center-drawn gold gradient divider (`scaleX: 0 → 1`), uppercase tracked subtitle (`letter-spacing: 0.28em`), 4 rising golden sparkles, and a custom SVG motif (dove) gliding gently across the top-right.
