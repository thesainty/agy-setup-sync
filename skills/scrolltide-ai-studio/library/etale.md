# Étale — Scallop & Crystal Perfume Scroll Film Rebuild Prompt

> One-shot prompt for an AI code generator (Claude Code, Cursor, v0, Bolt, etc.). Paste this entire file as a single prompt into an empty directory. It contains the exact, complete source of every file in the project — follow it literally and the result is pixel-for-pixel the original.

## What this project is

**Étale** is a one-page scroll film for a perfume, **ÉTALE N°01, Eau de Parfum** ("the hush between tides"), rendered live in three.js with no images, models, video or audio files: every surface, the sky, the sea, the shell and the bottle are generated in code. The page is 1100vh tall and the canvas is fixed behind it; scrolling drives **one unbroken camera move in six chapters**. It opens looking down at an **ivory scallop shell lying on ultramarine water**, with sharp caustic filaments rippling over the sea floor and the copy ("The hush / *between tides.*") at the left; moving the cursor drags ripples across the water. As you scroll, rings push out from the hull and **the upper valve hinges open** to reveal a **crystal sphere** lying in the iridescent mother-of-pearl cup (02 The shell). The sphere is the flacon: a ray-traced ball of thick glass holding champagne-coloured liquid, with the brand etched in frosted letters and a fluted gold cap. It **lifts toward the camera**, its shadow and a focused champagne caustic separating on the nacre (03 The notes), then the camera **swings down to the waterline** as day turns to dusk over a flat horizon and the lid stands up behind the bottle, reflected in the sea (04 The surface). The sphere **dives**, splashing rings and bubbles, and the camera follows it **through the surface** (the frame is split over-under at the waterline) into deep blue water with light shafts, marine snow and a **school of 280 fish** that flees the cursor (05 The deep). Finally a **frosted warm-pearl glass card** slides in, the sea blurred behind it, and the flacon hangs in its left half lit like a product shot, with the name, a description, notes (top, heart, base), accord bars, a 50 ml / 100 ml size and price picker and an Add to bag button (06 The flacon). Around the film sit a nav (wordmark, three chapter links, a Sound toggle, a bag counter), a chapter rail on the right, a 01 / 06 counter with a progress bar, a "Scroll to descend" cue that becomes a live altitude / depth gauge ("Above the surface 1.4 m"), a ring cursor, a loader ("Waiting for slack water") and an opt-in synthesised soundscape (surf and a pad, a chime as the shell opens, bubbles on the dive, everything low-passed underwater).

## Reproduce this exactly

The goal is a **byte-identical rebuild**, not an interpretation. Every file below is the real, final source of a shipped project. Write each one out verbatim.

- **Do not "improve" anything.** Not a track or a key time in `src/engine/timeline.ts`, not a colour in `src/engine/palette.ts`, not the shell constants in `src/engine/shellGeo.ts` (`SHELL`, `H_UPPER`, `H_LOWER`), not the IORs or `LIQUID_SIGMA` in `src/engine/orb.ts`, not `uFocus` in `src/engine/caustics.ts`, not `uShaftK` or the bloom threshold in `src/engine/post.ts`, not a chapter window in `src/content.ts`.
- **Do not substitute libraries or approaches.** The scene is **three.js** pinned at `0.170.0`. The shell is a parametric `BufferGeometry`, its material a patched `MeshPhysicalMaterial`; the crystal sphere is **ray-traced in a fragment shader**, not a glass material; the caustics, ripples, shafts and bloom are hand-written render passes. Smooth scrolling is **Lenis**. There is no GSAP, no Framer Motion and no postprocessing library.
- **Use the versions in `package.json` as written.** `three` and `@types/three` are pinned to an exact version on purpose: the shell material is patched by string-replacing three.js shader chunks, and those chunks change between releases.
- **Do not add files.** The complete file list is exactly what appears under **File:** below. There are no assets to download. The favicon is an inline SVG data URI in `index.html`, and the fonts come from npm.
- **Keep the comments.** Most of the shader constants are explained in place.
- If a scaffolding tool generates boilerplate (`App.css`, the Vite SVG logos, a starter `App.tsx`, a `README.md`, `tsconfig.app.json` / `tsconfig.node.json`, an ESLint config, files in `public/`), **delete it** rather than merging it in.

## Tech stack (required — do not substitute)

- Vite 6 + React 19 + **TypeScript** (`npm run lint` is `tsc --noEmit`)
- `@vitejs/plugin-react`: the React plugin
- Tailwind CSS v4 via the **`@tailwindcss/vite`** plugin. There is **no** `tailwind.config.js`. `src/index.css` imports Tailwind, declares the palette as `@theme` tokens and holds the page's own CSS: the copy blocks, the rail, the gauge, the shop card, the cursor and the loader.
- **three.js** `0.170.0` for the whole film (`src/engine/`), with `@types/three` at the same version.
- **Lenis** for smooth scrolling. The scroll position is read every frame and turned into the progress value `p` that drives the timeline.
- Fonts from **Fontsource**, imported in `src/main.tsx`: **Bodoni Moda** (display), **Inter** (body) and **IBM Plex Mono** (labels). They are bundled with the build; nothing is loaded from a font CDN.
- Audio is synthesised with the **Web Audio API** in `src/audio.ts`. There are no sound files.
- The dependency list in `package.json` below is complete and exact — do not add, remove, or substitute a package.

### package.json

```json
{
  "name": "etale",
  "private": true,
  "version": "0.0.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "vite build",
    "preview": "vite preview",
    "lint": "tsc --noEmit"
  },
  "dependencies": {
    "@fontsource-variable/bodoni-moda": "^5.3.0",
    "@fontsource-variable/inter": "^5.3.0",
    "@fontsource/ibm-plex-mono": "^5.3.0",
    "lenis": "^1.3.11",
    "react": "^19.1.0",
    "react-dom": "^19.1.0",
    "three": "0.170.0"
  },
  "devDependencies": {
    "@tailwindcss/vite": "^4.1.14",
    "@types/react": "^19.1.0",
    "@types/react-dom": "^19.1.0",
    "@types/three": "0.170.0",
    "@vitejs/plugin-react": "^5.0.4",
    "tailwindcss": "^4.1.14",
    "typescript": "~5.8.2",
    "vite": "^6.2.3"
  }
}
```

## Steps to build

1. Scaffold a new Vite React TypeScript project named `etale`, then delete every file the scaffolder generated under `src/` and `public/`, plus any ESLint config and the extra `tsconfig.app.json` / `tsconfig.node.json`. The project has no `public/` folder.
2. Write `package.json` exactly as given above and install with it.
3. Write `index.html`, `vite.config.ts`, `tsconfig.json`, `.gitignore` and everything under `src/` with the exact contents below. The GLSL lives inside TypeScript template strings; copy it character for character, since a changed constant is a visibly different film.
4. Run `npm run dev`. The loader fades once the shaders have compiled, and the closed shell lies on caustic water. Move the cursor over the water, then scroll slowly from top to bottom: the shell opens, the sphere rises, the camera swings to the horizon and dives, and the glass card ends the film. Use the chapter links and the rail to jump, switch the sound on and off, change the size on the card, and narrow the window to phone width. Then run `npm run lint` and `npm run build`; both must finish without errors. (`vite.config.ts` raises `chunkSizeWarningLimit` because three.js makes the main chunk large.)

## File: `index.html`

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
    <title>Étale — N°01, Eau de Parfum</title>
    <meta name="description" content="Étale N°01: sea spray, white orris and driftwood, kept in a sphere of crystal inside an ivory scallop. The hush between two tides." />
    <meta name="theme-color" content="#081634" />
    <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='-12 -12 24 24'%3E%3Crect x='-12' y='-12' width='24' height='24' rx='6' fill='%23081634'/%3E%3Cg fill='none' stroke='%23f6f1e8' stroke-width='1.1' stroke-linecap='round'%3E%3Cpath d='M-7.6 -5.4 C-10.6 1 -6.2 8.6 0 9.1 C6.2 8.6 10.6 1 7.6 -5.4'/%3E%3Cpath d='M0 -7.8 L0 9 M0 -7.8 L-5 7.6 M0 -7.8 L5 7.6 M0 -7.8 L-8.4 3.4 M0 -7.8 L8.4 3.4'/%3E%3C/g%3E%3C/svg%3E" />
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.tsx"></script>
  </body>
</html>
```

## File: `package.json`

```json
{
  "name": "etale",
  "private": true,
  "version": "0.0.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "vite build",
    "preview": "vite preview",
    "lint": "tsc --noEmit"
  },
  "dependencies": {
    "@fontsource-variable/bodoni-moda": "^5.3.0",
    "@fontsource-variable/inter": "^5.3.0",
    "@fontsource/ibm-plex-mono": "^5.3.0",
    "lenis": "^1.3.11",
    "react": "^19.1.0",
    "react-dom": "^19.1.0",
    "three": "0.170.0"
  },
  "devDependencies": {
    "@tailwindcss/vite": "^4.1.14",
    "@types/react": "^19.1.0",
    "@types/react-dom": "^19.1.0",
    "@types/three": "0.170.0",
    "@vitejs/plugin-react": "^5.0.4",
    "tailwindcss": "^4.1.14",
    "typescript": "~5.8.2",
    "vite": "^6.2.3"
  }
}
```

## File: `vite.config.ts`

```ts
import tailwindcss from '@tailwindcss/vite';
import react from '@vitejs/plugin-react';
import {defineConfig} from 'vite';

export default defineConfig({
  plugins: [react(), tailwindcss()],
  build: {target: 'es2020', chunkSizeWarningLimit: 1400},
});
```

## File: `tsconfig.json`

```json
{
  "compilerOptions": {
    "target": "ES2020",
    "useDefineForClassFields": true,
    "lib": ["ES2020", "DOM", "DOM.Iterable"],
    "module": "ESNext",
    "skipLibCheck": true,
    "moduleResolution": "bundler",
    "allowImportingTsExtensions": true,
    "resolveJsonModule": true,
    "isolatedModules": true,
    "noEmit": true,
    "jsx": "react-jsx",
    "strict": true,
    "noUnusedLocals": true,
    "noUnusedParameters": true,
    "noFallthroughCasesInSwitch": true
  },
  "include": ["src"]
}
```

## File: `.gitignore`

```
node_modules
dist
*.local
.DS_Store
```

## File: `src/main.tsx`

```tsx
import {StrictMode} from 'react';
import {createRoot} from 'react-dom/client';
import '@fontsource-variable/inter/wght.css';
import '@fontsource-variable/bodoni-moda/opsz.css';
import '@fontsource-variable/bodoni-moda/opsz-italic.css';
import '@fontsource/ibm-plex-mono/400.css';
import '@fontsource/ibm-plex-mono/500.css';
import App from './App';
import './index.css';

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <App />
  </StrictMode>,
);
```

## File: `src/index.css`

```css
@import 'tailwindcss';

@theme {
  --font-display: 'Bodoni Moda Variable', 'Bodoni 72', 'Didot', serif;
  --font-sans: 'Inter Variable', 'Inter', ui-sans-serif, system-ui, sans-serif;
  --font-mono: 'IBM Plex Mono', ui-monospace, 'SFMono-Regular', monospace;

  --color-pearl: #f6f1e8;
  --color-ink: #06122c;
  --color-sea: #0b2a66;
  --color-champagne: #dcc6a0;

  /* type scale: each step carries its own tracking (tighter as it grows) */
  --text-display: clamp(44px, 4.6vw, 84px);
  --text-display--line-height: 0.95;
  --text-display--letter-spacing: -0.021em;
  --text-display-sm: 40px;
  --text-display-sm--line-height: 0.98;
  --text-display-sm--letter-spacing: -0.018em;
  --text-brand: 64px;
  --text-brand--line-height: 1;
  --text-brand--letter-spacing: 0.13em;
  --text-price: 44px;
  --text-price--line-height: 1;
  --text-price--letter-spacing: -0.01em;
  --text-label: 11px;
  --text-label--line-height: 1.3;
  --text-label--letter-spacing: 0.2em;
  --text-copy: 15.5px;
  --text-copy--line-height: 1.62;
  --text-copy--letter-spacing: 0.002em;
}

:root {
  --halo: 0 1px 2px rgba(2, 8, 26, 0.6), 0 0 14px rgba(2, 8, 26, 0.5), 0 0 36px rgba(2, 8, 26, 0.38), 0 0 80px rgba(2, 8, 26, 0.22);
}

html {
  background: #081634;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
  scrollbar-width: none;
}
html::-webkit-scrollbar {
  display: none;
}
body {
  margin: 0;
  font-family: var(--font-sans);
  color: var(--color-pearl);
  background: #081634;
  overscroll-behavior: none;
}
@media (hover: hover) and (pointer: fine) {
  body.custom-cursor,
  body.custom-cursor * {
    cursor: none !important;
  }
}

.stage {
  position: fixed;
  inset: 0;
  width: 100vw;
  height: 100vh;
  height: 100lvh;
  touch-action: pan-y;
}
.stage canvas {
  display: block;
  width: 100%;
  height: 100%;
}

.halo {
  text-shadow: var(--halo);
}
.display {
  font-family: var(--font-display);
  font-weight: 420;
  font-optical-sizing: auto;
}
.display em {
  font-style: italic;
  font-weight: 400;
}

.copy-block {
  will-change: opacity, transform, filter;
}

.hairline {
  height: 1px;
  background: linear-gradient(90deg, rgba(246, 241, 232, 0.55), rgba(246, 241, 232, 0.16));
}

/* text link with a drawn underline */
.ulink {
  position: relative;
  padding-bottom: 6px;
}
.ulink::after {
  content: '';
  position: absolute;
  left: 0;
  right: 0;
  bottom: 0;
  height: 1px;
  background: currentColor;
  opacity: 0.7;
  transform-origin: right;
  transition: transform 0.6s cubic-bezier(0.7, 0, 0.2, 1);
}
.ulink:hover::after {
  transform: scaleX(0);
}
.ulink::before {
  content: '';
  position: absolute;
  left: 0;
  right: 0;
  bottom: 0;
  height: 1px;
  background: currentColor;
  transform: scaleX(0);
  transform-origin: left;
  transition: transform 0.6s 0.15s cubic-bezier(0.7, 0, 0.2, 1);
}
.ulink:hover::before {
  transform: scaleX(1);
}

/* size + accord chips */
.chip {
  border: 1px solid rgba(246, 241, 232, 0.32);
  transition: background-color 0.35s, color 0.35s, border-color 0.35s;
}
.chip:hover {
  border-color: rgba(246, 241, 232, 0.7);
}
.chip[aria-pressed='true'] {
  background: rgba(246, 241, 232, 0.94);
  color: var(--color-ink);
  border-color: rgba(246, 241, 232, 0.94);
}

/* size chips on the pearl card */
.chip-ink {
  border: 1px solid rgba(6, 18, 44, 0.22);
  color: var(--color-ink);
  transition: background-color 0.35s, color 0.35s, border-color 0.35s;
}
.chip-ink:hover {
  border-color: rgba(6, 18, 44, 0.55);
}
.chip-ink[aria-pressed='true'] {
  background: var(--color-ink);
  color: var(--color-pearl);
  border-color: var(--color-ink);
}

/* add to bag: a champagne tide rises through the pearl button on hover */
.tide-btn {
  position: relative;
  overflow: hidden;
  isolation: isolate;
  background: var(--color-pearl);
  color: var(--color-ink);
}
.tide-btn::before {
  content: '';
  position: absolute;
  inset: -40% -10%;
  z-index: -1;
  background: var(--color-champagne);
  border-radius: 45%;
  transform: translateY(105%) rotate(0deg);
  transition: transform 0.9s cubic-bezier(0.6, 0, 0.2, 1);
}
.tide-btn:hover::before {
  transform: translateY(18%) rotate(12deg);
}
.tide-btn.tide-ink {
  background: var(--color-ink);
  color: var(--color-pearl);
}
.tide-btn.tide-ink::before {
  background: #17407a;
}
.tide-btn .arrow {
  transition: transform 0.5s cubic-bezier(0.6, 0, 0.2, 1);
}
.tide-btn:hover .arrow {
  transform: translate(3px, -3px);
}

/* cursor: a ring that becomes a ripple on the water */
.cursor {
  position: fixed;
  left: 0;
  top: 0;
  z-index: 80;
  pointer-events: none;
  width: 30px;
  height: 30px;
  margin: -15px 0 0 -15px;
  border-radius: 999px;
  border: 1px solid rgba(246, 241, 232, 0.9);
  box-shadow: 0 0 0 1px rgba(2, 8, 26, 0.18), inset 0 0 0 1px rgba(2, 8, 26, 0.12);
  transition: width 0.35s, height 0.35s, margin 0.35s, background-color 0.35s, border-color 0.35s, opacity 0.4s;
}
.cursor.hot {
  width: 56px;
  height: 56px;
  margin: -28px 0 0 -28px;
  border-color: rgba(246, 241, 232, 0.95);
  background: rgba(246, 241, 232, 0.06);
}
.cursor-dot {
  position: fixed;
  left: 0;
  top: 0;
  z-index: 81;
  pointer-events: none;
  width: 4px;
  height: 4px;
  margin: -2px 0 0 -2px;
  border-radius: 999px;
  background: var(--color-pearl);
  mix-blend-mode: difference;
}
.cursor-ring {
  position: fixed;
  z-index: 79;
  pointer-events: none;
  width: 30px;
  height: 30px;
  margin: -15px 0 0 -15px;
  border-radius: 999px;
  border: 1px solid rgba(246, 241, 232, 0.6);
  animation: ripple 1.1s cubic-bezier(0.2, 0.7, 0.2, 1) forwards;
}
@keyframes ripple {
  from {
    transform: scale(0.4);
    opacity: 0.9;
  }
  to {
    transform: scale(3.2);
    opacity: 0;
  }
}

@keyframes cue {
  0% {
    transform: scaleY(0);
    transform-origin: top;
  }
  45% {
    transform: scaleY(1);
    transform-origin: top;
  }
  55% {
    transform: scaleY(1);
    transform-origin: bottom;
  }
  100% {
    transform: scaleY(0);
    transform-origin: bottom;
  }
}
.cue-line {
  animation: cue 2.4s cubic-bezier(0.65, 0, 0.35, 1) infinite;
}

@keyframes wave {
  0%,
  100% {
    transform: scaleY(0.35);
  }
  50% {
    transform: scaleY(1);
  }
}
.eq span {
  transform-origin: 50% 100%;
}
.eq.on span {
  animation: wave 1.1s ease-in-out infinite;
}
.eq.on span:nth-child(2) {
  animation-delay: -0.3s;
}
.eq.on span:nth-child(3) {
  animation-delay: -0.6s;
}
.eq.on span:nth-child(4) {
  animation-delay: -0.15s;
}

@keyframes bump {
  0% {
    transform: scale(1);
  }
  40% {
    transform: scale(1.4);
  }
  100% {
    transform: scale(1);
  }
}
.bump {
  animation: bump 0.5s cubic-bezier(0.3, 1.6, 0.5, 1);
}

/* letters of a headline rise one by one when a chapter arrives */
.rise > span {
  display: inline-block;
}

@media (prefers-reduced-motion: reduce) {
  .cue-line,
  .eq.on span {
    animation: none;
  }
}
```

## File: `src/content.ts`

```ts
// All copy + chapter windows. Progress p runs 0 → 1 across the whole (pinned) scroll.

export const BRAND = 'ÉTALE';
export const ENGRAVE_SUB = 'N°01 · EAU DE PARFUM';
export const SCROLL_VH = 1100;

export interface Chapter {
  id: string;
  num: string;
  rail: string;
  eyebrow: string;
  line1: string;
  line2: string;
  body: string;
  /** chapter span on the rail / counter */
  span: [number, number];
  fadeIn: [number, number] | null;
  fadeOut: [number, number] | null;
  /** where the rail scrolls to */
  anchor: number;
  /** desktop vertical placement of the copy */
  place: 'mid' | 'low';
}

export const CHAPTERS: Chapter[] = [
  {
    id: 'etale',
    num: '01',
    rail: 'Étale',
    eyebrow: 'N°01 — Eau de parfum',
    line1: 'The hush',
    line2: 'between tides.',
    body: 'Étale is the minute the sea stops moving. We kept it in crystal, and closed a shell around it.',
    span: [0, 0.1],
    fadeIn: null,
    fadeOut: [0.05, 0.09],
    anchor: 0,
    place: 'mid',
  },
  {
    id: 'shell',
    num: '02',
    rail: 'The shell',
    eyebrow: '02 — The shell',
    line1: 'Opened',
    line2: 'by the light.',
    body: 'A scallop of ivory and mother-of-pearl, shaped to hold one sphere of crystal — and nothing else.',
    span: [0.1, 0.28],
    fadeIn: [0.175, 0.215],
    fadeOut: [0.255, 0.285],
    anchor: 0.235,
    place: 'mid',
  },
  {
    id: 'notes',
    num: '03',
    rail: 'The notes',
    eyebrow: '03 — The composition',
    line1: 'Salt,',
    line2: 'warmed by skin.',
    body: 'A cool mineral opening that settles, slowly, into something close and warm.',
    span: [0.28, 0.45],
    fadeIn: [0.325, 0.365],
    fadeOut: [0.425, 0.455],
    anchor: 0.4,
    place: 'mid',
  },
  {
    id: 'surface',
    num: '04',
    rail: 'The surface',
    eyebrow: '04 — The surface',
    line1: 'The horizon',
    line2: 'goes quiet.',
    body: 'No wind, no wake. Only long light on flat water, and the scent settling close.',
    span: [0.45, 0.64],
    fadeIn: [0.56, 0.595],
    fadeOut: [0.648, 0.672],
    anchor: 0.615,
    place: 'low',
  },
  {
    id: 'deep',
    num: '05',
    rail: 'The deep',
    eyebrow: '05 — Beneath the surface',
    line1: 'Below,',
    line2: 'only blue.',
    body: 'Fathoms of slow water. A trail that lingers the way light lingers under the surface.',
    span: [0.64, 0.82],
    fadeIn: [0.74, 0.77],
    fadeOut: [0.812, 0.838],
    anchor: 0.785,
    place: 'mid',
  },
  {
    id: 'flacon',
    num: '06',
    rail: 'The flacon',
    eyebrow: '',
    line1: '',
    line2: '',
    body: '',
    span: [0.82, 1.0001],
    fadeIn: [0.885, 0.93],
    fadeOut: null,
    anchor: 1,
    place: 'mid',
  },
];

export const NOTES = [
  {tier: 'Top', value: 'Sea spray · bergamot'},
  {tier: 'Heart', value: 'White orris · fleur de sel'},
  {tier: 'Base', value: 'Driftwood · ambrette'},
];

export const SIZES = [
  {id: '50', label: '50 ml', price: 165},
  {id: '100', label: '100 ml', price: 240},
];

export const ACCORDS = [
  {name: 'Marine', share: 46},
  {name: 'Mineral', share: 32},
  {name: 'Woody', share: 22},
];

export const NAV = [
  {label: 'The shell', p: 0.235},
  {label: 'The notes', p: 0.4},
  {label: 'The deep', p: 0.785},
];

export function chapterAt(p: number) {
  for (let i = CHAPTERS.length - 1; i >= 0; i--) if (p >= CHAPTERS[i].span[0]) return i;
  return 0;
}

/** visibility 0..1 and vertical travel for a chapter at progress p */
export function blockState(c: Chapter, p: number) {
  const r = (x: number, a: number, b: number) => Math.min(1, Math.max(0, (x - a) / (b - a)));
  const e = (t: number) => t * t * (3 - 2 * t);
  const i = c.fadeIn ? e(r(p, c.fadeIn[0], c.fadeIn[1])) : 1;
  const o = c.fadeOut ? e(r(p, c.fadeOut[0], c.fadeOut[1])) : 0;
  return {a: i * (1 - o), y: (1 - i) * 26 - o * 26, i, o};
}
```

## File: `src/audio.ts`

```ts
// Fully synthesised ambience (no audio files). Surf from filtered noise with a slow swell, a low open-fifth
// pad, a small chime when the shell opens, bubble blips when the orb dives — and everything is muffled through
// a low-pass that closes as the camera goes under. Off by default.

export class Ambience {
  private ctx: AudioContext | null = null;
  private master: GainNode | null = null;
  private under: BiquadFilterNode | null = null;
  private surf: GainNode | null = null;
  on = false;

  private boot() {
    const ctx = new AudioContext();
    this.ctx = ctx;
    const master = ctx.createGain();
    master.gain.value = 0;
    master.connect(ctx.destination);
    this.master = master;
    const under = ctx.createBiquadFilter();
    under.type = 'lowpass';
    under.frequency.value = 12000;
    under.Q.value = 0.5;
    under.connect(master);
    this.under = under;

    const len = ctx.sampleRate * 4;
    const buf = ctx.createBuffer(1, len, ctx.sampleRate);
    const d = buf.getChannelData(0);
    let last = 0;
    for (let i = 0; i < len; i++) {
      last = (last + 0.02 * (Math.random() * 2 - 1)) / 1.02;
      d[i] = last * 3.4;
    }

    // surf: band-passed brown noise breathing on a ~9 s swell
    const src = ctx.createBufferSource();
    src.buffer = buf;
    src.loop = true;
    const bp = ctx.createBiquadFilter();
    bp.type = 'bandpass';
    bp.frequency.value = 520;
    bp.Q.value = 0.55;
    const surf = ctx.createGain();
    surf.gain.value = 0.07;
    this.surf = surf;
    const swell = ctx.createOscillator();
    swell.frequency.value = 0.11;
    const amt = ctx.createGain();
    amt.gain.value = 0.05;
    swell.connect(amt).connect(surf.gain);
    src.connect(bp).connect(surf).connect(under);
    src.start();
    swell.start();

    // pad: D2 · A2 · E3 · F#3
    const lp = ctx.createBiquadFilter();
    lp.type = 'lowpass';
    lp.frequency.value = 680;
    const pad = ctx.createGain();
    pad.gain.value = 0.045;
    lp.connect(pad).connect(under);
    [73.42, 110, 164.81, 185].forEach((f, i) => {
      for (const det of [-5, 4]) {
        const o = ctx.createOscillator();
        o.type = i === 0 ? 'sine' : 'triangle';
        o.frequency.value = f;
        o.detune.value = det;
        const g = ctx.createGain();
        g.gain.value = i === 0 ? 0.34 : 0.11;
        o.connect(g).connect(lp);
        o.start();
      }
    });
    const lfo = ctx.createOscillator();
    lfo.frequency.value = 0.04;
    const lfoAmt = ctx.createGain();
    lfoAmt.gain.value = 240;
    lfo.connect(lfoAmt).connect(lp.frequency);
    lfo.start();
  }

  toggle() {
    if (!this.ctx) this.boot();
    const ctx = this.ctx!;
    if (ctx.state === 'suspended') void ctx.resume();
    this.on = !this.on;
    this.master!.gain.cancelScheduledValues(ctx.currentTime);
    this.master!.gain.setTargetAtTime(this.on ? 0.9 : 0, ctx.currentTime, 0.6);
    return this.on;
  }

  /** 0 above water … 1 deep: closes the low-pass and quiets the surf */
  setUnder(x: number) {
    if (!this.ctx || !this.under || !this.surf) return;
    const t = this.ctx.currentTime;
    this.under.frequency.setTargetAtTime(12000 * Math.pow(0.035, x), t, 0.25);
  }

  chime() {
    if (!this.on || !this.ctx) return;
    const ctx = this.ctx;
    const t = ctx.currentTime;
    [1174.7, 1760, 2349.3].forEach((f, i) => {
      const o = ctx.createOscillator();
      o.type = 'sine';
      o.frequency.value = f;
      const g = ctx.createGain();
      g.gain.setValueAtTime(0, t + i * 0.06);
      g.gain.linearRampToValueAtTime(0.045 / (i + 1), t + i * 0.06 + 0.01);
      g.gain.exponentialRampToValueAtTime(0.0004, t + 2.2 - i * 0.3);
      o.connect(g).connect(this.under!);
      o.start(t);
      o.stop(t + 2.4);
    });
  }

  bubbles() {
    if (!this.on || !this.ctx) return;
    const ctx = this.ctx;
    const t0 = ctx.currentTime;
    for (let i = 0; i < 9; i++) {
      const t = t0 + i * 0.07 + Math.random() * 0.05;
      const o = ctx.createOscillator();
      o.type = 'sine';
      const f = 380 + Math.random() * 520;
      o.frequency.setValueAtTime(f, t);
      o.frequency.exponentialRampToValueAtTime(f * 2.2, t + 0.08);
      const g = ctx.createGain();
      g.gain.setValueAtTime(0, t);
      g.gain.linearRampToValueAtTime(0.05, t + 0.008);
      g.gain.exponentialRampToValueAtTime(0.0005, t + 0.12);
      o.connect(g).connect(this.master!);
      o.start(t);
      o.stop(t + 0.14);
    }
  }
}
```

## File: `src/engine/card.ts`

```ts
import * as THREE from 'three';
import {FULLSCREEN_VERT, SHARED_PARS} from './glsl';
import {PAL} from './palette';
import {U} from './uniforms';
import {col} from './util';

/**
 * The shop card, painted INTO the scene image before the flacon is composited: a pane of frosted glass (the live sea
 * blurred from the scene's mip chain under a translucent warm-pearl tint, top highlight, sheen, a clear refracting
 * bevel and a rim light) that frames the flacon and the product details. Because the orb refracts this image, the
 * flacon is seen against the glass, and it throws a soft shadow with a champagne light spot onto it.
 */
const FRAG = /* glsl */ `
uniform sampler2D tScene;     // the scene, with a mip chain
uniform vec2 uRes;
uniform vec4 uCard;           // x, y, w, h in drawing-buffer px (origin bottom-left)
uniform float uCardR;
uniform float uCardOn;
uniform vec3 uCardCol;
uniform float uCardTint;      // how much pearl is mixed into the frosted glass (0 = clear frost)
uniform vec3 uOrbPx;          // flacon centre (px, origin bottom-left) and radius in px
varying vec2 vUv;
${SHARED_PARS}

float sdRR(vec2 p, vec2 b, float r) {
  vec2 q = abs(p) - b + r;
  return length(max(q, 0.0)) + min(max(q.x, q.y), 0.0) - r;
}

void main() {
  vec2 px = vUv * uRes;
  float k = uRes.y / 900.0;
  vec3 col = textureLod(tScene, vUv, 0.0).rgb;
  vec2 hb = uCard.zw * 0.5;
  vec2 cen = uCard.xy + hb;
  float d = sdRR(px - cen, hb, uCardR);
  // the glass floats a little above the sea: a soft shadow around it
  if (d > 0.0) col *= 1.0 - 0.18 * exp(-d / (36.0 * k)) * uCardOn;
  if (d < 1.5) {
    vec2 g = vec2(sdRR(px - cen + vec2(1.0, 0.0), hb, uCardR) - sdRR(px - cen - vec2(1.0, 0.0), hb, uCardR),
                  sdRR(px - cen + vec2(0.0, 1.0), hb, uCardR) - sdRR(px - cen - vec2(0.0, 1.0), hb, uCardR));
    g = normalize(g + 1e-5);
    // frost: a wide, smooth blur of the live sea from the scene's mip chain
    vec3 fro = vec3(0.0);
    for (int i = 0; i < 8; i++) {
      float fi = float(i);
      vec2 o = vec2(cos(fi * 2.39996), sin(fi * 2.39996)) * sqrt((fi + 0.5) / 8.0) * 26.0 * k;
      fro += textureLod(tScene, (px + o) / uRes, 4.3).rgb;
    }
    fro /= 8.0;
    float l = dot(fro, vec3(0.2126, 0.7152, 0.0722));
    fro = max(mix(vec3(l), fro, 1.2), 0.0) * 1.12 + 0.03;
    vec2 q = (px - uCard.xy) / uCard.zw;
    // translucent pearl tint, lighter toward the top; a faint diagonal sheen
    vec3 tint = uCardCol * mix(0.92, 1.06, q.y);
    vec3 cc = mix(fro, tint, uCardTint);
    cc += vec3(1.0, 0.99, 0.97) * 0.07 * smoothstep(0.45, 1.0, q.y);
    float sheen = exp(-pow((q.x * 0.8 + q.y * 0.55 - 0.78) * 7.0, 2.0));
    cc += vec3(1.0) * 0.035 * sheen;
    float sh = texture2D(uCaustic, q * vec2(0.42, 0.32) + vec2(uTime * 0.004, uTime * 0.002)).g;
    cc *= 0.988 + 0.024 * sh;
    // the flacon's soft shadow on the glass, and the light it focuses
    vec2 o = (px - (uOrbPx.xy + vec2(0.34, -0.8) * uOrbPx.z)) / (uOrbPx.z * vec2(1.1, 0.4));
    cc *= 1.0 - 0.14 * exp(-dot(o, o) * 1.3);
    vec2 o2 = (px - (uOrbPx.xy + vec2(0.3, -0.82) * uOrbPx.z)) / (uOrbPx.z * vec2(0.4, 0.12));
    cc += uLiquidTint * 0.22 * exp(-dot(o2, o2) * 2.2);
    // bevel: the edge is clear glass that bends the unblurred sea inward, with a bright rim on the lit side
    float t = clamp(-d / (13.0 * k), 0.0, 1.0);
    float slope = pow(1.0 - t, 2.0);
    vec2 off = -g * slope * 10.0 * k;
    vec3 edge = vec3(textureLod(tScene, (px + off * 1.1) / uRes, 0.0).r, textureLod(tScene, (px + off) / uRes, 0.0).g, textureLod(tScene, (px + off * 0.9) / uRes, 0.0).b);
    cc = mix(cc, edge * 1.08 + 0.03, slope * 0.6);
    float rim = exp(-pow((d + 0.8 * k) / (1.2 * k), 2.0));
    float lit = max(dot(g, normalize(vec2(-0.6, 0.8))), 0.0);
    cc += vec3(1.0, 0.99, 0.97) * (rim * (0.28 + 0.4 * lit) + slope * lit * 0.08);
    col = mix(col, cc, smoothstep(1.0, -1.0, d) * uCardOn);
  }
  gl_FragColor = vec4(col, 1.0);
}
`;

export class Card {
  readonly rt = new THREE.WebGLRenderTarget(2, 2, {type: THREE.HalfFloatType, depthBuffer: false, generateMipmaps: false});
  readonly mat: THREE.ShaderMaterial;
  private scene = new THREE.Scene();
  private cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);

  constructor() {
    this.mat = new THREE.ShaderMaterial({
      uniforms: {
        ...U,
        tScene: {value: null},
        uRes: {value: new THREE.Vector2(1, 1)},
        uCard: {value: new THREE.Vector4()},
        uCardR: {value: 22},
        uCardOn: {value: 0},
        uCardCol: {value: col(PAL.card)},
        uOrbPx: {value: new THREE.Vector3(0, 0, 1)},
        uCardTint: {value: 0.52},
      },
      vertexShader: FULLSCREEN_VERT,
      fragmentShader: FRAG,
      depthTest: false,
      depthWrite: false,
    });
    const q = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), this.mat);
    q.frustumCulled = false;
    this.scene.add(q);
  }

  setSize(w: number, h: number) {
    this.rt.setSize(w, h);
    this.mat.uniforms.uRes.value.set(w, h);
  }

  render(renderer: THREE.WebGLRenderer, sceneTex: THREE.Texture) {
    this.mat.uniforms.tScene.value = sceneTex;
    const prev = renderer.getRenderTarget();
    renderer.setRenderTarget(this.rt);
    renderer.render(this.scene, this.cam);
    renderer.setRenderTarget(prev);
    return this.rt.texture;
  }

  dispose() {
    this.rt.dispose();
    this.mat.dispose();
  }
}
```

## File: `src/engine/caustics.ts`

```ts
import * as THREE from 'three';
import {FULLSCREEN_VERT, SHARED_PARS} from './glsl';
import {U} from './uniforms';

const RES = 768;

/**
 * Caustics as a light-focusing field. A beam entering the surface at p lands on the floor at
 * q = p + F·∇h(p); its brightness there is 1 / |det(I + F·∇∇h)| — bright where neighbouring rays converge.
 * h is nine slow directional waves (analytic gradient + Hessian) plus the ripple sim (finite differences).
 * Evaluated per texel (one fixed-point step from q back to p), so the filaments are smooth curves with no
 * facets, and each colour channel focuses a touch differently (dispersion fringes).
 */
const FRAG = /* glsl */ `
${SHARED_PARS}
uniform vec4 uRegion;
uniform float uFocus;
uniform float uRippleFocus;
uniform float uDisp;
varying vec2 vUv;

void waves(vec2 p, out vec2 g, out vec3 H) {
  g = vec2(0.0);
  H = vec3(0.0);
  for (int i = 0; i < 9; i++) {
    float fi = float(i);
    float ang = fi * 2.39996 + 0.4;
    vec2 d = vec2(cos(ang), sin(ang));
    float lambda = mix(1.3, 3.2, fract(fi * 0.618 + 0.13));
    float k = 6.2831853 / lambda;
    float a = 0.0155 * lambda;
    float w = sqrt(9.8 * k) * 0.32;
    float ph = dot(d, p) * k - w * uTime + fi * 1.7;
    float c = cos(ph), s = sin(ph);
    g += a * k * c * d;
    H -= a * k * k * s * vec3(d.x * d.x, d.y * d.y, d.x * d.y);
  }
}

float rh(vec2 uv) { return texture2D(uRipple, uv).r; }
void rippleD(vec2 xz, out vec2 g, out vec3 H) {
  vec2 uv = (xz - uRippleRegion.xy) / uRippleRegion.z;
  float e = uRippleRegion.w * 1.5;
  float cell = uRippleRegion.z * e;
  float c0 = rh(uv);
  float xp = rh(uv + vec2(e, 0.0)), xm = rh(uv - vec2(e, 0.0));
  float zp = rh(uv + vec2(0.0, e)), zm = rh(uv - vec2(0.0, e));
  float pp = rh(uv + vec2(e, e)), pm = rh(uv + vec2(e, -e)), mp = rh(uv + vec2(-e, e)), mm = rh(uv - vec2(e, e));
  vec2 b = smoothstep(vec2(0.0), vec2(0.1), uv) * smoothstep(vec2(0.0), vec2(0.1), 1.0 - uv);
  float k = uRippleAmp * b.x * b.y;
  g = vec2(xp - xm, zp - zm) / (2.0 * cell) * k;
  H = vec3(xp - 2.0 * c0 + xm, zp - 2.0 * c0 + zm, (pp - pm - mp + mm) * 0.25) / (cell * cell) * k;
}

void main() {
  vec2 q = uRegion.xy + vUv * uRegion.z;
  vec2 g, gr;
  vec3 H, Hr;
  waves(q, g, H);
  rippleD(q, gr, Hr);
  vec2 p = q - (g * uFocus + gr * uRippleFocus);
  waves(p, g, H);
  rippleD(p, gr, Hr);
  vec3 Ht = H * uFocus + Hr * uRippleFocus;
  vec3 I;
  for (int c = 0; c < 3; c++) {
    vec3 h = Ht * (1.0 + uDisp * (float(c) - 1.0));
    float det = (1.0 + h.x) * (1.0 + h.y) - h.z * h.z;
    I[c] = 1.0 / max(abs(det), 0.16);
  }
  gl_FragColor = vec4(min(I, vec3(6.0)) * 0.78, 1.0);
}
`;

export class Caustics {
  readonly rt: THREE.WebGLRenderTarget;
  readonly region: THREE.Vector4;
  readonly mat: THREE.ShaderMaterial;
  private scene = new THREE.Scene();
  private cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);

  constructor(minX: number, minZ: number, size: number) {
    this.region = new THREE.Vector4(minX, minZ, size, 0);
    this.rt = new THREE.WebGLRenderTarget(RES, RES, {
      type: THREE.HalfFloatType,
      format: THREE.RGBAFormat,
      depthBuffer: false,
      generateMipmaps: true,
      minFilter: THREE.LinearMipmapLinearFilter,
      magFilter: THREE.LinearFilter,
    });
    this.mat = new THREE.ShaderMaterial({
      uniforms: {...U, uRegion: {value: this.region}, uFocus: {value: 0.85}, uRippleFocus: {value: 1.6}, uDisp: {value: 0.07}},
      vertexShader: FULLSCREEN_VERT,
      fragmentShader: FRAG,
      depthTest: false,
      depthWrite: false,
    });
    const mesh = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), this.mat);
    mesh.frustumCulled = false;
    this.scene.add(mesh);
  }

  get texture() {
    return this.rt.texture;
  }

  render(renderer: THREE.WebGLRenderer) {
    const prev = renderer.getRenderTarget();
    renderer.setRenderTarget(this.rt);
    renderer.render(this.scene, this.cam);
    renderer.setRenderTarget(prev);
  }

  dispose() {
    this.rt.dispose();
    this.mat.dispose();
  }
}
```

## File: `src/engine/Engine.ts`

```ts
import * as THREE from 'three';
import {Caustics} from './caustics';
import {Floor} from './floor';
import {FULLSCREEN_VERT} from './glsl';
import {LAYER_MIRROR, LAYER_ORB, makeEngraving, Orb, ORB_R} from './orb';
import {PAL, SUN_AZIMUTH} from './palette';
import {LAYER_FX, Particles} from './particles';
import {Card} from './card';
import {Post} from './post';
import {Ripples} from './ripples';
import {School} from './school';
import {Shell} from './shell';
import {H_LOWER, SHELL} from './shellGeo';
import {buildEnvironment, createSky} from './sky';
import {EVENTS, makeFrame, sample} from './timeline';
import {U} from './uniforms';
import {clamp, clamp01, col, damp, DEG, smoothstep} from './util';
import {LAYER_MAIN, Water} from './water';

export type EngineEvent = 'open' | 'rise' | 'tilt' | 'splash' | 'surface';

const COPY_FRAG = /* glsl */ `
uniform sampler2D tColor;
uniform sampler2D tDepth;
varying vec2 vUv;
void main() {
  gl_FragColor = textureLod(tColor, vUv, 0.0);
  gl_FragDepth = texture2D(tDepth, vUv).r;
}
`;

const REGION = {minX: -9, minZ: -9, size: 18};

function makeRT(samples: number, mips = false) {
  const rt = new THREE.WebGLRenderTarget(2, 2, {type: THREE.HalfFloatType, samples, depthBuffer: true, stencilBuffer: false});
  rt.depthTexture = new THREE.DepthTexture(2, 2, THREE.UnsignedIntType);
  rt.texture.generateMipmaps = mips;
  if (mips) rt.texture.minFilter = THREE.LinearMipmapLinearFilter;
  return rt;
}

export class Engine {
  readonly renderer: THREE.WebGLRenderer;
  readonly scene = new THREE.Scene();
  readonly camera = new THREE.PerspectiveCamera(30, 1, 0.05, 2000);
  readonly frame = makeFrame();
  shell!: Shell;
  orb!: Orb;
  water!: Water;
  floor!: Floor;
  caustics!: Caustics;
  ripples!: Ripples;
  school!: School;
  particles!: Particles;
  post!: Post;
  target = 0;
  p = 0;
  time = 0;
  wake = 0;
  ready = false;
  calm = 1;
  onEvent?: (e: EngineEvent) => void;
  /** 0 above water … 1 fully under (for audio / UI) */
  submerged = 0;

  // the scene needs MSAA; the compose target only adds the orb (analytic edge AA) and particles
  // mip chain on the scene: the glass card frosts from it (a wide, smooth blur for free)
  private sceneRT = makeRT(4, true);
  private hdrRT = makeRT(0);
  private copyScene = new THREE.Scene();
  private copyMat: THREE.ShaderMaterial;
  private ortho = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
  private sun!: THREE.DirectionalLight;
  private dpr = 1;
  private maxDpr = 1.5;
  private w = 1;
  private h = 1;
  private bw = 1;
  private bh = 1;
  private mouse = {x: 0, y: 0, sx: 0, sy: 0, inside: false, moved: 0};
  private hitPrev = new THREE.Vector3(1e9, 0, 0);
  private ray = new THREE.Raycaster();
  private rayO = new THREE.Vector3();
  private rayD = new THREE.Vector3();
  private last = 0;
  private slow = 0;
  private frames = 0;
  private prevP = 0;
  private prevValve = 0;
  private ringAcc = 0;
  private bobT = 0;
  private prevOrbY = 0.27;
  private introDrop = false;
  private cardRect = {x: 0, y: 0, w: 0, h: 0, r: 22};
  private card = new Card();
  private tmp = new THREE.Vector3();
  private tmp2 = new THREE.Vector3();
  private camT = new THREE.Vector3();
  private euler = new THREE.Euler(0, 0, 0, 'YXZ');
  private viewProj = new THREE.Matrix4();
  private invViewProj = new THREE.Matrix4();
  private mainMask = 0;
  private skyA = {z: col(PAL.zenithDay), s: col(PAL.skyDay), h: col(PAL.horizonDay), g: col(PAL.sunGlowDay)};
  private skyB = {z: col(PAL.zenithDusk), s: col(PAL.skyDusk), h: col(PAL.horizonDusk), g: col(PAL.sunGlowDusk)};
  private sunDay = col(PAL.sun).multiplyScalar(2.9);
  private sunDusk = col('#ffd5a6').multiplyScalar(2.4);

  constructor(private canvas: HTMLCanvasElement) {
    this.renderer = new THREE.WebGLRenderer({canvas, antialias: false, alpha: false, powerPreference: 'high-performance', stencil: false, depth: true});
    this.renderer.toneMapping = THREE.NoToneMapping;
    // every scene pass renders linear HDR into targets; the final pass encodes sRGB itself. Linear output also
    // keeps compileAsync's program variants identical to the ones the render-target passes use.
    this.renderer.outputColorSpace = THREE.LinearSRGBColorSpace;
    this.renderer.autoClear = false;
    this.renderer.shadowMap.enabled = true;
    this.renderer.shadowMap.type = THREE.PCFSoftShadowMap;
    this.renderer.shadowMap.autoUpdate = false;
    this.calm = matchMedia('(prefers-reduced-motion: reduce)').matches ? 0.25 : 1;
    this.copyMat = new THREE.ShaderMaterial({
      uniforms: {tColor: {value: null}, tDepth: {value: null}},
      vertexShader: FULLSCREEN_VERT,
      fragmentShader: COPY_FRAG,
      depthTest: true,
      depthWrite: true,
      depthFunc: THREE.AlwaysDepth,
    });
    const q = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), this.copyMat);
    q.frustumCulled = false;
    this.copyScene.add(q);
    this.camera.layers.set(0);
    this.camera.layers.enable(LAYER_MAIN);
    // particles render with the scene, so they sit behind the glass card (frosted) instead of on top of it
    this.camera.layers.enable(LAYER_FX);
    this.mainMask = this.camera.layers.mask;
  }

  async init(onProgress: (f: number) => void, brand: string, sub: string) {
    performance.mark('shell:init');
    const r = this.renderer;
    this.applySky(0, 58 * DEG);
    this.scene.environment = buildEnvironment(r);
    this.scene.environmentIntensity = 0.95;
    this.scene.add(createSky());
    onProgress(0.15);

    this.ripples = new Ripples(REGION.minX, REGION.minZ, REGION.size);
    U.uRippleRegion.value.copy(this.ripples.region);
    U.uRipple.value = this.ripples.texture;
    this.caustics = new Caustics(REGION.minX, REGION.minZ, REGION.size);
    U.uCaustic.value = this.caustics.texture;
    U.uCausticRegion.value.copy(this.caustics.region);
    this.water = new Water();
    this.floor = new Floor();
    this.scene.add(this.water.mesh, this.floor.mesh);
    onProgress(0.3);

    this.shell = new Shell();
    this.scene.add(this.shell.float);
    const engraving = await makeEngraving(brand, sub);
    this.orb = new Orb(engraving);
    this.scene.add(this.orb.group);
    this.school = new School();
    this.scene.add(this.school.mesh);
    this.particles = new Particles();
    this.scene.add(this.particles.snow, this.particles.bubbles);
    onProgress(0.5);

    // light: the sun (shadows), a soft cool fill from the camera side, sky/sea hemisphere
    this.sun = new THREE.DirectionalLight(col(PAL.sunLight), 3.0);
    this.sun.castShadow = true;
    this.sun.shadow.mapSize.set(2048, 2048);
    const sc = this.sun.shadow.camera;
    sc.left = -4.2;
    sc.right = 4.2;
    sc.top = 4.2;
    sc.bottom = -4.2;
    sc.near = 0.5;
    sc.far = 40;
    this.sun.shadow.bias = -0.0004;
    this.sun.shadow.normalBias = 0.03;
    this.sun.target.position.set(0, 0.4, -0.4);
    this.scene.add(this.sun, this.sun.target);
    const fill = new THREE.DirectionalLight(col(PAL.fillLight), 0.6);
    fill.position.set(2.5, 6, 10);
    const hemi = new THREE.HemisphereLight(col('#c9d6ee'), col('#0c2a63'), 0.3);
    this.scene.add(fill, hemi);
    // lights on every layer: each pass (mirror, main, orb, fx) then sees the same light setup → one program each
    for (const l of [this.sun, fill, hemi]) l.layers.enableAll();

    this.post = new Post();
    this.maxDpr = Math.min(window.devicePixelRatio || 1, 1.5);
    this.dpr = this.maxDpr;
    this.resize();
    this.apply(0);
    onProgress(0.65);

    performance.mark('shell:compile');
    this.school.mesh.visible = true;
    await r.compileAsync(this.scene, this.camera);
    performance.measure('shell compile', 'shell:compile');
    onProgress(0.85);
    // warm every pass and program variant (both mirrors, clip planes, shafts) before revealing
    this.renderFrame(1 / 60, true);
    performance.measure('shell init', 'shell:init');
    this.ready = true;
    onProgress(1);
  }

  setProgress(p: number) {
    this.target = clamp01(p);
  }

  /** pointer in NDC (−1…1, y up) */
  setPointer(x: number, y: number, inside: boolean) {
    if (Math.abs(x - this.mouse.x) + Math.abs(y - this.mouse.y) > 1e-4) this.mouse.moved = 1;
    this.mouse.x = x;
    this.mouse.y = y;
    this.mouse.inside = inside;
  }

  /** a tap on the water: a larger drop */
  tap() {
    const hit = this.waterHit();
    if (hit) this.ripples.drop(hit.x, hit.z, 0.34, 0.16);
  }

  /** product lens rect in CSS px (from the DOM), with its corner radius */
  setCard(x: number, y: number, w: number, h: number, r: number) {
    this.cardRect = {x, y, w, h, r};
  }

  resize() {
    const w = this.canvas.clientWidth || window.innerWidth;
    const h = this.canvas.clientHeight || window.innerHeight;
    this.w = w;
    this.h = h;
    this.renderer.setPixelRatio(this.dpr);
    this.renderer.setSize(w, h, false);
    const s = this.renderer.getDrawingBufferSize(new THREE.Vector2());
    this.bw = s.x;
    this.bh = s.y;
    this.sceneRT.setSize(s.x, s.y);
    this.hdrRT.setSize(s.x, s.y);
    this.water?.setSize(s.x, s.y);
    this.post?.setSize(s.x, s.y);
    this.card.setSize(s.x, s.y);
    this.camera.aspect = w / h;
    this.camera.updateProjectionMatrix();
  }

  private applySky(dusk: number, sunElev: number) {
    const az = SUN_AZIMUTH * DEG;
    U.uSunW.value.set(-Math.sin(az) * Math.cos(sunElev), Math.sin(sunElev), -Math.cos(az) * Math.cos(sunElev));
    const hx = U.uSunW.value.x / 1.333;
    const hz = U.uSunW.value.z / 1.333;
    U.uLightW.value.set(hx, Math.sqrt(Math.max(0.01, 1 - hx * hx - hz * hz)), hz);
    U.uZenith.value.lerpColors(this.skyA.z, this.skyB.z, dusk);
    U.uSky.value.lerpColors(this.skyA.s, this.skyB.s, dusk);
    U.uHorizon.value.lerpColors(this.skyA.h, this.skyB.h, dusk);
    U.uSunGlow.value.lerpColors(this.skyA.g, this.skyB.g, dusk);
    U.uSunCol.value.lerpColors(this.sunDay, this.sunDusk, dusk);
  }

  /** scene state for the current progress */
  private apply(dt: number) {
    const f = sample(this.p, this.frame);
    const t = this.time;
    const calm = this.calm;
    U.uTime.value = t * (0.35 + 0.65 * calm);
    this.applySky(f.dusk, f.sunElev);
    if (this.sun) {
      this.sun.color.copy(U.uSunCol.value).multiplyScalar(1 / 2.9);
      this.sun.intensity = 2.9;
      this.sun.position.copy(this.sun.target.position).addScaledVector(U.uSunW.value, 16);
    }

    // ---- camera rig: orbit around the target, lens shift for composition, cursor parallax
    this.mouse.sx = damp(this.mouse.sx, this.mouse.x, 2.6, dt);
    this.mouse.sy = damp(this.mouse.sy, this.mouse.y, 2.6, dt);
    const aspect = this.w / this.h;
    const top = smoothstep(55 * DEG, 72 * DEG, f.elev);
    // overhead chapters drift on a slow orbit so the shell's volume reads; cursor parallax everywhere
    const yaw = this.mouse.sx * 1.8 * DEG * calm + Math.sin(t * 0.21) * 2.4 * DEG * calm * top;
    const elev = Math.min(f.elev, 89 * DEG) + this.mouse.sy * 1.4 * DEG * calm;
    this.camT.set(0, f.ty, f.tz);
    const tanH = Math.tan((f.fov * DEG) / 2);
    const need = 1.95 / (tanH * aspect); // keep the shell (≈3.1 wide) in frame on narrow screens
    let dist = Math.max(f.dist, aspect < 1.25 ? need : 0);
    const wake = smoothstep(0, 1, this.wake);
    dist += (1 - wake) * 1.4 * top;
    const ce = Math.cos(elev);
    this.camera.position.set(this.camT.x + ce * Math.sin(yaw) * dist, this.camT.y + Math.sin(elev) * dist, this.camT.z + ce * Math.cos(yaw) * dist);
    this.euler.set(-elev, yaw, 0, 'YXZ');
    this.camera.quaternion.setFromEuler(this.euler);
    this.camera.fov = f.fov;
    const portrait = aspect < 0.9;
    const offX = aspect > 1.1 ? f.shiftX * this.w : 0;
    const offY = portrait ? this.h * (0.09 + 0.04 * top + 0.11 * f.lens) : 0;
    this.camera.setViewOffset(this.w, this.h, offX, offY, this.w, this.h);
    this.camera.updateProjectionMatrix();
    this.camera.updateMatrixWorld();
    U.uCamW.value.copy(this.camera.position);
    const camY = this.camera.position.y;
    this.submerged = smoothstep(0.4, -0.6, camY);

    // ---- shell + orb
    this.shell.update(f.valve, t, calm, f.waves);
    this.shell.float.updateMatrixWorld(true);
    this.shell.hinge.getWorldPosition(U.uHingeW.value);
    U.uValveAng.value = f.valve;
    const rest = 1 - smoothstep(0.27, 0.33, this.p);
    const bobY = this.shell.float.position.y - SHELL.ys;
    const hover = (1 - rest) * (1 - f.lens * 0.3);
    const o = this.orb.group;
    o.position.set(0, f.orbY + bobY * rest + Math.sin(t * 0.9) * 0.022 * hover * calm, f.orbZ);
    // lying flat in the cup; as it lifts it turns to face the camera, then follows the camera's elevation
    const orbRx = -(90 * DEG + (f.elev - 90 * DEG) * f.rise);
    o.rotation.set(orbRx, Math.sin(t * 0.37) * 0.05 * hover * calm + Math.sin(t * 0.21) * 0.22 * f.lens * calm, Math.sin(t * 0.55) * 0.02 * hover * calm, 'YXZ');
    o.updateMatrixWorld(true);
    this.orb.centerWorld(this.tmp);
    U.uOrb.value.set(this.tmp.x, this.tmp.y, this.tmp.z, ORB_R);

    // waterline of the floating hull (where the cup's outer dome crosses y = 0)
    const hullY = this.shell.float.position.y;
    const k = Math.sqrt(clamp(1 - hullY / H_LOWER, 0.05, 1));
    const rx = k * SHELL.rho;
    const rz = k * SHELL.rho * 1.02;
    const cz = SHELL.hingeZ + SHELL.c;
    this.water.uniforms.uHullE.value.set(0, cz, rx, rz);
    this.ripples.setHull(0, cz, rx, rz, true);

    this.floor.setDepth(f.floor);
    U.uWaveAmp.value = f.waves;
    U.uUnderLight.value = 1;
    U.uClarity.value = f.clarity;
    this.floor.uniforms.uCausticGain.value = 1.0;
    this.orb.uniforms.uGlow.value = 0.32 + 0.1 * this.submerged + 0.12 * f.lens;
    // the flacon is lit as a product once it is the subject: partly while it sinks, fully on the card
    U.uProduct.value = Math.min(0.92, 0.55 * this.submerged + 0.45 * f.lens);

    this.post.shaftsOn = camY < 1.2;
    this.post.shaftMat.uniforms.uShaftK.value = 0.06;
    const pf = this.post.finalMat.uniforms;
    pf.uPortOn.value = 1 - smoothstep(0.7, 1.2, Math.abs(camY));
    pf.uFade.value = wake;
    const cu = this.card.mat.uniforms;
    const L = this.cardRect;
    const d = this.dpr;
    cu.uCardOn.value = f.lens;
    cu.uCard.value.set(L.x * d, (this.h - L.y - L.h) * d, L.w * d, L.h * d);
    cu.uCardR.value = L.r * d;
    {
      // flacon centre + radius in drawing-buffer px (origin bottom-left) for its shadow on the card
      const c = this.tmp.set(U.uOrb.value.x, U.uOrb.value.y, U.uOrb.value.z).project(this.camera);
      const cx = ((c.x + 1) / 2) * this.bw;
      const cy = ((c.y + 1) / 2) * this.bh;
      const up = this.tmp2.set(0, 1, 0).applyQuaternion(this.camera.quaternion).multiplyScalar(ORB_R).add(new THREE.Vector3(U.uOrb.value.x, U.uOrb.value.y, U.uOrb.value.z)).project(this.camera);
      cu.uOrbPx.value.set(cx, cy, Math.abs(((up.y + 1) / 2) * this.bh - cy));
    }
    pf.uExposure.value = 1.0;
    pf.uCopyShade.value = f.copyShade;

    this.particles.setPixelScale(this.bh / (2 * Math.tan((f.fov * DEG) / 2)));
    return f;
  }

  private waterHit() {
    this.ray.setFromCamera(new THREE.Vector2(this.mouse.x, this.mouse.y), this.camera);
    const o = this.ray.ray.origin;
    const dv = this.ray.ray.direction;
    if (o.y <= 0.05 || dv.y >= -1e-3) return null;
    const t = -o.y / dv.y;
    return this.tmp2.copy(o).addScaledVector(dv, t);
  }

  private events(dt: number) {
    const a = this.prevP;
    const b = this.p;
    if (b > a) {
      if (a < EVENTS.open && b >= EVENTS.open) this.onEvent?.('open');
      if (a < EVENTS.rise && b >= EVENTS.rise) this.onEvent?.('rise');
      if (a < EVENTS.tilt && b >= EVENTS.tilt) this.onEvent?.('tilt');
    }
    this.prevP = b;

    // the lid moving through its arc pushes rings out from the hull
    const v = this.frame.valve;
    this.ringAcc += Math.abs(v - this.prevValve);
    this.prevValve = v;
    // the floating shell's gentle bob keeps sending faint rings out
    this.bobT += dt;
    if (this.bobT > 2.3 && this.p < 0.62) {
      this.bobT = 0;
      this.ripples.ring(0.1, 0.014);
    }
    if (this.ringAcc > 16 * DEG && this.frame.elev > 55 * DEG) {
      this.ripples.ring(0.18, 0.06 + Math.min(0.08, this.ringAcc * 0.05));
      this.ringAcc = 0;
    }

    // the orb meeting the water
    const oy = U.uOrb.value.y;
    if ((this.prevOrbY > 0 && oy <= 0) || (this.prevOrbY < 0 && oy >= 0)) {
      this.ripples.drop(U.uOrb.value.x, U.uOrb.value.z, 0.62, oy <= 0 ? 0.32 : 0.16);
      this.onEvent?.(oy <= 0 ? 'splash' : 'surface');
    }
    const fall = this.prevOrbY - oy;
    if (oy < 0.05 && oy > -1.4 && fall > 0) {
      this.tmp.set(U.uOrb.value.x, Math.min(oy + 0.1, -0.05), U.uOrb.value.z);
      this.particles.burst(this.tmp, Math.min(40, Math.round(fall * 220)), ORB_R * 0.9);
    }
    this.prevOrbY = oy;

    // cursor on the water: a trail of small drops; the school flees the cursor underwater
    if (this.wake > 0.6 && !this.introDrop) {
      this.introDrop = true;
      this.ripples.drop(2.1, 0.9, 0.3, 0.18);
    }
    if (this.mouse.inside && this.mouse.moved > 0 && this.p < 0.66) {
      const hit = this.waterHit();
      if (hit) {
        const moved = hit.distanceTo(this.hitPrev);
        if (moved > 0.06) {
          this.ripples.drop(hit.x, hit.z, 0.15, Math.min(0.05, 0.012 + moved * 0.05));
          this.hitPrev.copy(hit);
        }
      }
    }
    this.mouse.moved = Math.max(0, this.mouse.moved - dt * 4);
  }

  private renderFrame(dt: number, warm = false) {
    const r = this.renderer;
    dt = Math.min(dt, 0.1);
    this.time += dt;
    if (this.ready) this.wake = Math.min(1, this.wake + dt / 1.8);
    this.p = damp(this.p, this.target, 6.5, dt);
    if (Math.abs(this.p - this.target) < 1e-5) this.p = this.target;
    const f = this.apply(dt);
    this.events(dt);

    // fish + bubbles
    let ro: THREE.Vector3 | null = null;
    let rd: THREE.Vector3 | null = null;
    if (this.mouse.inside && f.fish > 0) {
      this.ray.setFromCamera(new THREE.Vector2(this.mouse.x, this.mouse.y), this.camera);
      ro = this.rayO.copy(this.ray.ray.origin);
      rd = this.rayD.copy(this.ray.ray.direction);
    }
    this.orb.centerWorld(this.tmp);
    this.school.update(dt, warm ? 1 : f.fish, this.tmp, ro, rd);
    this.tmp.set(0, ORB_R + 0.38, 0).applyMatrix4(this.orb.group.matrixWorld);
    this.particles.update(dt, warm ? 1 : this.submerged, this.p > 0.7 ? this.tmp : null);

    // simulations
    this.ripples.step(r, 2);
    U.uRipple.value = this.ripples.texture;
    const camY = this.camera.position.y;
    if (f.floor < 15.5 || camY < 1.2 || warm) this.caustics.render(r);

    // reflections (also the moment the shadow map refreshes)
    r.shadowMap.needsUpdate = true;
    const mirrorMask = (1 << 0) | (1 << LAYER_MIRROR);
    const needTop = warm || (camY > -0.9 && f.elev < 62 * DEG);
    this.water.renderMirrors(r, this.scene, this.camera, needTop, warm || camY < 0.9, mirrorMask);

    // main scene → HDR (MSAA + depth)
    this.camera.layers.mask = this.mainMask;
    r.setRenderTarget(this.sceneRT);
    r.setClearColor(0x000000, 1);
    r.clear(true, true, false);
    r.render(this.scene, this.camera);

    // compose: scene colour + depth, then the ray-traced orb, then particles
    r.setRenderTarget(this.hdrRT);
    r.clear(true, true, false);
    // the shop card is painted into the scene image first, so the flacon sits in front of it and refracts it
    const bg = f.lens > 0.001 || warm ? this.card.render(r, this.sceneRT.texture) : this.sceneRT.texture;
    r.setRenderTarget(this.hdrRT);
    this.copyMat.uniforms.tColor.value = bg;
    this.copyMat.uniforms.tDepth.value = this.sceneRT.depthTexture;
    r.render(this.copyScene, this.ortho);
    this.orb.update(this.camera, bg, this.sceneRT.depthTexture, this.bw, this.bh, dt);
    this.camera.layers.set(LAYER_ORB);
    r.render(this.scene, this.camera);
    this.camera.layers.mask = this.mainMask;

    // post
    this.viewProj.multiplyMatrices(this.camera.projectionMatrix, this.camera.matrixWorldInverse);
    this.invViewProj.copy(this.viewProj).invert();
    this.post.render(r, this.hdrRT.texture, this.hdrRT.depthTexture!, this.invViewProj);
  }

  /** drop resolution if the GPU can't hold ~40 fps */
  private adapt(dt: number) {
    this.frames++;
    if (this.frames < 90) return;
    this.slow = this.slow * 0.95 + (dt > 1 / 38 ? 1 : 0) * 0.05;
    if (this.slow > 0.6 && this.dpr > 0.75) {
      this.dpr = Math.max(0.75, this.dpr - 0.25);
      this.slow = 0;
      this.frames = 0;
      this.resize();
    }
  }

  tick(now: number) {
    const dt = this.last ? (now - this.last) / 1000 : 1 / 60;
    this.last = now;
    this.renderFrame(dt);
    this.adapt(dt);
  }

  dispose() {
    this.sceneRT.dispose();
    this.hdrRT.dispose();
    this.post?.dispose();
    this.card.dispose();
    this.ripples?.dispose();
    this.caustics?.dispose();
    this.renderer.dispose();
  }
}
```

## File: `src/engine/floor.ts`

```ts
import * as THREE from 'three';
import {NOISE, ORB_LIGHT, RIPPLE, SHARED_PARS, SHELL_OUTLINE, SWELL, WATER} from './glsl';
import {PAL} from './palette';
import {U} from './uniforms';
import {col} from './util';
import {LAYER_MAIN} from './water';

const VERT = /* glsl */ `
varying vec3 vWorld;
void main() {
  vec4 w = modelMatrix * vec4(position, 1.0);
  vWorld = w.xyz;
  gl_Position = projectionMatrix * viewMatrix * w;
}
`;

const FRAG = /* glsl */ `
uniform float uDepth;
uniform float uCausticGain;
uniform vec3 uSand;
varying vec3 vWorld;
${SHARED_PARS}
${NOISE}
${WATER}
${SWELL}
${RIPPLE}
${SHELL_OUTLINE}
${ORB_LIGHT}

vec3 surfN(vec2 xz) {
  vec3 s = swell(xz);
  vec3 r = ripple(xz);
  vec2 g = s.yz + r.yz;
  return normalize(vec3(-g.x, 1.0, -g.y));
}

void main() {
  vec3 P = vWorld;
  vec3 d = P - uCamW;
  float dist = length(d);
  vec3 dir = d / dist;
  vec3 S = uCamW + dir * min(uPortT, dist);
  vec3 Pf = P;
  vec3 start = S;
  float L;
  if (S.y > 0.0) {
    // the view ray enters the water at X, bends, and lands on the floor at Pf
    float tx = S.y / max(-dir.y, 1e-4);
    vec3 X = S + dir * tx;
    vec3 T = refract(dir, surfN(X.xz), 1.0 / 1.333);
    if (dot(T, T) < 1e-6 || T.y > -1e-3) T = dir;
    Pf = X + T * ((-uDepth - X.y) / T.y);
    L = distance(X, Pf);
    start = X;
    dir = T;
  } else {
    L = underLen(S, P);
  }

  // sunlight on the floor: focused by the surface (caustics), blocked by the shell and the orb before it enters
  vec3 Lw = uLightW;
  float down = uDepth / max(Lw.y, 0.05);
  vec3 caus;
  {
    vec2 cq = Pf.xz + Lw.xz * down;
    vec2 cuv = (cq - uCausticRegion.xy) / uCausticRegion.z;
    vec2 ce = smoothstep(vec2(0.0), vec2(0.1), cuv) * smoothstep(vec2(0.0), vec2(0.1), 1.0 - cuv);
    vec3 fb = vec3(0.85 + 0.3 * vnoise(cq * 0.9 + uTime * 0.06));
    caus = mix(fb, texture2D(uCaustic, clamp(cuv, 0.0, 1.0)).rgb, ce.x * ce.y);
  }
  vec3 Xs = vec3(Pf.x + Lw.x * down, 0.0, Pf.z + Lw.z * down);
  float sh = shellShadowAt(Xs, uSunW, 0.2 + 0.06 * uDepth) * mix(1.0, orbShade(Xs), 0.8);
  vec3 sun = uSunCol * exp(-uSigma * down) * max(Lw.y, 0.0);

  // pale sand: long soft ripple marks, slow patchiness
  float n = vnoise(Pf.xz * 0.45) * 0.6 + vnoise(Pf.xz * 1.7) * 0.4;
  float rip = 0.5 + 0.5 * sin(Pf.x * 2.3 + Pf.z * 1.05 + n * 5.0);
  float fine = vnoise(Pf.xz * 11.0);
  vec3 alb = uSand * (0.72 + 0.28 * n) * (0.9 + 0.1 * rip) * (0.95 + 0.1 * fine);
  vec3 amb = uScatterShallow * 0.5 * exp(-uSigma * uDepth * 0.5) * uUnderLight;
  vec3 direct = sun * (mix(vec3(0.3), caus, 0.92) * sh + (1.0 - sh) * 0.2) * uCausticGain;
  vec3 c = alb * (direct + amb);

  vec3 Tr = exp(-uSigma * L * uClarity);
  c = c * Tr + inScatter(start, dir) * (1.0 - Tr);
  gl_FragColor = vec4(c, 1.0);
}
`;

export class Floor {
  readonly mesh: THREE.Mesh;
  readonly uniforms: Record<string, THREE.IUniform>;

  constructor() {
    this.uniforms = {
      ...U,
      uDepth: {value: 3.2},
      uCausticGain: {value: 1},
      uSand: {value: col(PAL.sand)},
    };
    const g = new THREE.PlaneGeometry(2400, 2400, 1, 1);
    g.rotateX(-Math.PI / 2);
    this.mesh = new THREE.Mesh(g, new THREE.ShaderMaterial({uniforms: this.uniforms, vertexShader: VERT, fragmentShader: FRAG}));
    this.mesh.layers.set(LAYER_MAIN);
    this.mesh.frustumCulled = false;
  }

  setDepth(d: number) {
    this.uniforms.uDepth.value = d;
    this.mesh.position.y = -d;
  }
}
```

## File: `src/engine/glsl.ts`

```ts
// Shared GLSL. Every scene material includes SHARED_PARS (the uniform block in uniforms.ts) and whichever
// function blocks it needs. Uniforms that a shader doesn't use are dropped by the compiler.

export const SHARED_PARS = /* glsl */ `
uniform float uTime;
uniform vec3 uCamW;
uniform float uPortT;
uniform float uFogMode;
uniform vec3 uSigma;
uniform vec3 uScatterShallow;
uniform vec3 uScatterDeep;
uniform vec3 uSunW;
uniform vec3 uLightW;
uniform vec3 uSunCol;
uniform vec3 uZenith;
uniform vec3 uSky;
uniform vec3 uHorizon;
uniform vec3 uSunGlow;
uniform float uWaveAmp;
uniform sampler2D uRipple;
uniform vec4 uRippleRegion;
uniform float uRippleAmp;
uniform vec4 uOrb;
uniform vec3 uLiquidTint;
uniform vec3 uHingeW;
uniform float uValveAng;
uniform float uUnderLight;
uniform sampler2D uCaustic;
uniform vec4 uCausticRegion;
uniform float uClarity;
uniform float uProduct;
`;

export const NOISE = /* glsl */ `
float hash12(vec2 p) {
  vec3 p3 = fract(vec3(p.xyx) * 0.1031);
  p3 += dot(p3, p3.yzx + 33.33);
  return fract((p3.x + p3.y) * p3.z);
}
vec3 hash33(vec3 p3) {
  p3 = fract(p3 * vec3(0.1031, 0.1030, 0.0973));
  p3 += dot(p3, p3.yxz + 33.33);
  return fract((p3.xxy + p3.yxx) * p3.zyx);
}
float vnoise(vec2 p) {
  vec2 i = floor(p), f = fract(p);
  vec2 u = f * f * (3.0 - 2.0 * f);
  return mix(mix(hash12(i), hash12(i + vec2(1.0, 0.0)), u.x),
             mix(hash12(i + vec2(0.0, 1.0)), hash12(i + vec2(1.0, 1.0)), u.x), u.y);
}
vec2 grad2(vec2 p) {
  float a = hash12(p) * 6.2831853;
  return vec2(cos(a), sin(a));
}
// 2D gradient noise, quintic fade (C2), with analytic derivatives: vec3(value, d/dx, d/dy)
vec3 gnoise2d(vec2 p) {
  vec2 i = floor(p), f = fract(p);
  vec2 u = f * f * f * (f * (f * 6.0 - 15.0) + 10.0);
  vec2 du = 30.0 * f * f * (f * (f - 2.0) + 1.0);
  vec2 ga = grad2(i), gb = grad2(i + vec2(1.0, 0.0)), gc = grad2(i + vec2(0.0, 1.0)), gd = grad2(i + vec2(1.0, 1.0));
  float va = dot(ga, f);
  float vb = dot(gb, f - vec2(1.0, 0.0));
  float vc = dot(gc, f - vec2(0.0, 1.0));
  float vd = dot(gd, f - vec2(1.0, 1.0));
  float k = va - vb - vc + vd;
  float v = va + u.x * (vb - va) + u.y * (vc - va) + u.x * u.y * k;
  vec2 d = ga + u.x * (gb - ga) + u.y * (gc - ga) + u.x * u.y * (ga - gb - gc + gd)
         + du * (vec2(vb, vc) - va + u.yx * k);
  return vec3(v, d);
}
vec3 grad3(vec3 p) {
  return normalize(hash33(p) * 2.0 - 1.0 + 1e-4);
}
// 3D gradient noise, quintic fade, with analytic derivatives: vec4(value, d/dx, d/dy, d/dz)
vec4 gnoise3d(vec3 p) {
  vec3 i = floor(p), f = fract(p);
  vec3 u = f * f * f * (f * (f * 6.0 - 15.0) + 10.0);
  vec3 du = 30.0 * f * f * (f * (f - 2.0) + 1.0);
  vec3 ga = grad3(i);
  vec3 gb = grad3(i + vec3(1.0, 0.0, 0.0));
  vec3 gc = grad3(i + vec3(0.0, 1.0, 0.0));
  vec3 gd = grad3(i + vec3(1.0, 1.0, 0.0));
  vec3 ge = grad3(i + vec3(0.0, 0.0, 1.0));
  vec3 gf = grad3(i + vec3(1.0, 0.0, 1.0));
  vec3 gg = grad3(i + vec3(0.0, 1.0, 1.0));
  vec3 gh = grad3(i + vec3(1.0, 1.0, 1.0));
  float va = dot(ga, f);
  float vb = dot(gb, f - vec3(1.0, 0.0, 0.0));
  float vc = dot(gc, f - vec3(0.0, 1.0, 0.0));
  float vd = dot(gd, f - vec3(1.0, 1.0, 0.0));
  float ve = dot(ge, f - vec3(0.0, 0.0, 1.0));
  float vf = dot(gf, f - vec3(1.0, 0.0, 1.0));
  float vg = dot(gg, f - vec3(0.0, 1.0, 1.0));
  float vh = dot(gh, f - vec3(1.0, 1.0, 1.0));
  float k1 = vb - va, k2 = vc - va, k3 = ve - va;
  float k4 = va - vb - vc + vd, k5 = va - vc - ve + vg, k6 = va - vb - ve + vf;
  float k7 = -va + vb + vc - vd + ve - vf - vg + vh;
  float v = va + k1 * u.x + k2 * u.y + k3 * u.z + k4 * u.x * u.y + k5 * u.y * u.z + k6 * u.z * u.x + k7 * u.x * u.y * u.z;
  vec3 d = ga + (gb - ga) * u.x + (gc - ga) * u.y + (ge - ga) * u.z
         + (ga - gb - gc + gd) * u.x * u.y + (ga - gc - ge + gg) * u.y * u.z + (ga - gb - ge + gf) * u.z * u.x
         + (-ga + gb + gc - gd + ge - gf - gg + gh) * u.x * u.y * u.z
         + du * vec3(k1 + k4 * u.y + k6 * u.z + k7 * u.y * u.z,
                     k2 + k4 * u.x + k5 * u.z + k7 * u.x * u.z,
                     k3 + k5 * u.y + k6 * u.x + k7 * u.x * u.y);
  return vec4(v, d);
}
`;

// Sky radiance by direction. Colours come from uniforms that the engine blends from day → dusk with the sun.
export const SKY = /* glsl */ `
vec3 skyColor(vec3 d) {
  float y = d.y;
  float h = max(y, 0.0);
  vec3 c = mix(uHorizon, uSky, smoothstep(0.0, 0.3, h));
  c = mix(c, uZenith, smoothstep(0.25, 1.0, h));
  if (y < 0.0) c = mix(uHorizon * 0.92, uHorizon * 0.5, smoothstep(0.0, -0.3, y));
  // soft high cloud, sheared by perspective toward the horizon
  vec2 cp = d.xz / max(d.y, 0.06) * 0.55 + vec2(uTime * 0.006, uTime * 0.003);
  float cl = vnoise(cp * 1.3) * 0.55 + vnoise(cp * 3.1 + 4.0) * 0.3 + vnoise(cp * 7.3 + 9.0) * 0.15;
  cl = smoothstep(0.42, 0.85, cl) * smoothstep(0.02, 0.25, y);
  c = mix(c, mix(uHorizon, vec3(1.0), 0.35) * 1.08, cl * 0.42);
  float s = max(dot(d, uSunW), 0.0);
  c += uSunGlow * (0.16 * pow(s, 5.0) + 0.5 * pow(s, 42.0)) * (0.55 + 0.45 * smoothstep(-0.03, 0.08, y));
  c += uSunCol * pow(s, 2200.0) * 30.0 * smoothstep(-0.005, 0.015, y);
  // long low stratus, very faint — gives the dusk horizon some texture
  float band = exp(-abs(y - 0.045) * 30.0) * smoothstep(-0.01, 0.02, y);
  float st = vnoise(vec2(atan(d.x, -d.z) * 9.0, y * 140.0)) * vnoise(vec2(atan(d.x, -d.z) * 3.0 + 7.0, y * 60.0));
  c = mix(c, uHorizon * 1.06 + uSunGlow * 0.06, band * st * 0.45);
  c = mix(c, uHorizon * 1.03, exp(-abs(y) * 22.0) * 0.32);
  return c;
}
// Product-studio softboxes, used only as the orb's environment: crisp rectangular highlights on the glass.
float softbox(vec3 d, vec3 c, vec3 up, vec2 size, float soft) {
  float k = dot(d, c);
  if (k <= 0.0) return 0.0;
  vec3 right = normalize(cross(c, up));
  vec3 upv = cross(right, c);
  vec2 q = vec2(dot(d, right), dot(d, upv)) / k;
  vec2 e = smoothstep(size, size - soft, abs(q));
  return e.x * e.y;
}
vec3 studio(vec3 d) {
  float a = softbox(d, normalize(vec3(-0.62, 0.5, 0.6)), vec3(0.0, 1.0, 0.0), vec2(0.22, 0.62), 0.12);
  float b = softbox(d, normalize(vec3(0.78, 0.18, 0.6)), vec3(0.0, 1.0, 0.0), vec2(0.07, 0.75), 0.05);
  float c = softbox(d, normalize(vec3(0.0, 1.0, 0.12)), vec3(0.0, 0.0, -1.0), vec2(0.6, 0.6), 0.4);
  return vec3(1.0, 0.975, 0.94) * (a * 2.2 + b * 1.6 + c * 0.5);
}
`;

// The water volume. Every material calls waterVolume() on its final colour, so absorption and in-scatter are
// consistent whether the camera is above, below, or straddling the surface (the "dome port" over-under shot):
// each pixel's ray starts at the port, uPortT in front of the camera, and only its submerged length is fogged.
export const WATER = /* glsl */ `
float underLen(vec3 a, vec3 b) {
  float ya = a.y, yb = b.y;
  float L = distance(a, b);
  float r = 0.0;
  if (ya < 0.0 && yb < 0.0) r = L;
  else if (ya < 0.0 || yb < 0.0) {
    float t = ya / (ya - yb);
    r = ya < 0.0 ? L * t : L * (1.0 - t);
  }
  return r;
}
vec3 inScatter(vec3 start, vec3 dir) {
  // colour of the water a mean free path along the ray: brighter near the surface, ultramarine-black below
  vec3 q = start + dir * 5.0;
  float dq = max(0.0, -min(q.y, 0.0));
  vec3 c = mix(uScatterDeep, uScatterShallow, exp(-dq * 0.34));
  float fwd = pow(max(dot(dir, uLightW), 0.0), 4.0);
  return c * (1.0 + fwd * 1.2) * uUnderLight;
}
vec3 waterVolumeLen(vec3 col, vec3 wp, vec3 start, vec3 dir, float L) {
  float depth = max(0.0, -wp.y);
  col *= exp(-uSigma * depth * 0.85);   // light reaching a submerged point has crossed water on the way down
  vec3 T = exp(-uSigma * L * uClarity);
  return col * T + inScatter(start, dir) * (1.0 - T);
}
// sunlight focused by the surface onto a submerged point (1 = flat water)
vec3 causticAt(vec3 wp) {
  float dep = max(-wp.y, 0.0);
  vec2 e = wp.xz + uLightW.xz * (dep / max(uLightW.y, 0.05));
  vec2 cuv = (e - uCausticRegion.xy) / uCausticRegion.z;
  vec2 b = smoothstep(vec2(0.0), vec2(0.1), cuv) * smoothstep(vec2(0.0), vec2(0.1), 1.0 - cuv);
  return mix(vec3(1.0), texture2D(uCaustic, clamp(cuv, 0.0, 1.0)).rgb, b.x * b.y);
}
vec3 waterVolume(vec3 col, vec3 wp) {
  vec3 d = wp - uCamW;
  float dist = max(length(d), 1e-4);
  vec3 dir = d / dist;
  vec3 s = uCamW + dir * min(uPortT, dist);
  float L = underLen(s, wp);
  if (uFogMode > 1.5) {          // TIR mirror: the whole (reflected) path is under water
    s = uCamW;
    L = dist;
  } else if (uFogMode > 0.5) {   // above-water mirror: no water at all
    L = 0.0;
  }
  vec3 res = col;
  if (L > 0.0 || (wp.y < 0.0 && uFogMode < 0.5)) res = waterVolumeLen(col, wp, s, dir, L);
  return res;
}
`;

// Ocean swell: directional waves + gradient noise. vec3(height, d/dx, d/dz), scaled by uWaveAmp.
export const SWELL = /* glsl */ `
vec3 wave(vec2 p, vec2 dir, float lambda, float amp, float ph) {
  float k = 6.2831853 / lambda;
  float w = sqrt(9.8 * k) * 0.5;
  float a = dot(dir, p) * k - w * uTime + ph;
  return vec3(amp * sin(a), amp * k * cos(a) * dir);
}
vec3 swell(vec2 p) {
  vec3 h = wave(p, vec2(0.96, 0.28), 7.5, 0.05, 0.0);
  h += wave(p, vec2(0.74, -0.67), 4.6, 0.032, 1.3);
  h += wave(p, vec2(0.31, 0.95), 3.1, 0.02, 2.1);
  h += wave(p, vec2(-0.55, 0.83), 1.9, 0.011, 4.2);
  h += wave(p, vec2(0.99, -0.12), 1.25, 0.0065, 0.7);
  vec3 n = gnoise2d(p * 0.55 + vec2(uTime * 0.05, uTime * 0.031));
  h += vec3(n.x, n.yz * 0.55) * 0.03;
  return h * uWaveAmp;
}
`;

export const RIPPLE = /* glsl */ `
// ripple sim height + gradient (world units); fades to zero at the edge of the simulated region
vec3 ripple(vec2 xz) {
  vec2 uv = (xz - uRippleRegion.xy) / uRippleRegion.z;
  if (uv.x <= 0.0 || uv.y <= 0.0 || uv.x >= 1.0 || uv.y >= 1.0) return vec3(0.0);
  float e = uRippleRegion.w;
  float h = texture2D(uRipple, uv).r;
  float hx = texture2D(uRipple, uv + vec2(e, 0.0)).r - texture2D(uRipple, uv - vec2(e, 0.0)).r;
  float hz = texture2D(uRipple, uv + vec2(0.0, e)).r - texture2D(uRipple, uv - vec2(0.0, e)).r;
  float cell = uRippleRegion.z * e;
  vec2 edge = smoothstep(vec2(0.0), vec2(0.1), uv) * smoothstep(vec2(0.0), vec2(0.1), 1.0 - uv);
  return vec3(h, hx / (2.0 * cell), hz / (2.0 * cell)) * uRippleAmp * edge.x * edge.y;
}
`;

// GLSL twin of shellGeo.ts outlineR(): the valve outline in polar form around the umbo.
export const SHELL_OUTLINE = /* glsl */ `
const float SH_C = 1.45;
const float SH_RHO = 1.55;
const float SH_EARW = 0.74;
const float SH_EARV = 0.5;
const float SH_EARSLOPE = 0.62;
const float SH_B = 1.3;
const float SH_RIBS = 17.0;
float smaxk(float a, float b, float k) {
  float h = max(k - abs(a - b), 0.0) / k;
  return max(a, b) + h * h * k * 0.25;
}
float ribProfile(float th) {
  float u = (th + SH_B) / (2.0 * SH_B);
  if (u <= 0.0 || u >= 1.0) return 0.0;
  float f = 0.5 - 0.5 * cos(u * SH_RIBS * 6.2831853);
  return pow(f, 0.55);
}
float valveR(float th) {
  float s = sin(th), c = cos(th);
  float body = SH_C * c + sqrt(max(0.0, SH_RHO * SH_RHO - SH_C * SH_C * s * s));
  float as = abs(s);
  float ear = min(SH_EARW / max(as + SH_EARSLOPE * c, 1e-4), c > 1e-4 ? SH_EARV / c : 1e9);
  float r = smaxk(body, ear, 0.05);
  float inBody = 1.0 - smoothstep(SH_B * 0.92, SH_B * 1.02, abs(th));
  return r * (1.0 + 0.016 * (ribProfile(th) - 0.5) * inBody);
}
// signed: >0 inside the outline of a valve, for an in-plane point (x, v) with the umbo at the origin
float valveInside(vec2 xv) {
  if (xv.y < -0.01) return -1.0;
  float th = atan(xv.x, max(xv.y, 1e-4));
  return valveR(clamp(th, -1.5707963, 1.5707963)) - length(xv);
}
// Fraction of sunlight that passes the shell + orb on its way to a point X at the water surface, travelling
// along L (toward the sun). Valves are treated as their outline in a plane — fine for soft floor shadows.
float shellShadowAt(vec3 X, vec3 L, float soft) {
  float lit = 1.0;
  // lower valve: commissure plane y = hinge.y
  float t = (uHingeW.y - X.y) / max(L.y, 1e-3);
  vec3 Y = X + L * t;
  float ins = valveInside(vec2(Y.x, Y.z - uHingeW.z));
  lit *= 1.0 - smoothstep(-soft, soft, ins);
  // upper valve: plane through the hinge, rotated open by uValveAng
  vec3 vAx = vec3(0.0, sin(uValveAng), cos(uValveAng));
  vec3 nAx = vec3(0.0, cos(uValveAng), -sin(uValveAng));
  float dn = dot(L, nAx);
  if (abs(dn) > 1e-3) {
    float tu = dot(uHingeW - X, nAx) / dn;
    if (tu > 0.0) {
      vec3 Yu = X + L * tu;
      float insU = valveInside(vec2(Yu.x, dot(Yu - uHingeW, vAx)));
      lit *= 1.0 - 0.92 * smoothstep(-soft, soft, insU);
    }
  }
  return lit;
}
`;

// A clear crystal sphere's footprint in sunlight: partial shadow with a darker rim and a champagne focus spot.
export const ORB_LIGHT = /* glsl */ `
float orbShade(vec3 wp) {
  if (uOrb.w <= 0.0) return 1.0;
  vec3 oc = uOrb.xyz - wp;
  float tc = dot(oc, uSunW);
  if (tc <= 0.0) return 1.0;
  float R = uOrb.w;
  float d = length(oc - uSunW * tc);
  float soft = R * 0.12 + tc * 0.035;
  float disk = 1.0 - smoothstep(R - soft, R + soft, d);
  float rim = smoothstep(R * 0.5, R * 0.92, d) * disk;
  return 1.0 - disk * 0.32 - rim * 0.42;
}
vec3 orbCaustic(vec3 wp) {
  if (uOrb.w <= 0.0) return vec3(0.0);
  vec3 oc = uOrb.xyz - wp;
  float tc = dot(oc, uSunW);
  if (tc <= 0.0) return vec3(0.0);
  float R = uOrb.w;
  float d = length(oc - uSunW * tc);
  float f = 1.55 * R;                                  // ball-lens focal distance from the centre (n ≈ 1.5)
  float w = R * abs(tc - f) / f * 0.75 + R * 0.07;     // spot radius grows away from focus
  float k = min((R * 0.42 / w) * (R * 0.42 / w), 14.0);
  return uLiquidTint * k * exp(-d * d / (w * w)) * 0.55;
}
`;

export const FULLSCREEN_VERT = /* glsl */ `
varying vec2 vUv;
void main() { vUv = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }
`;
```

## File: `src/engine/materials.ts`

```ts
import * as THREE from 'three';
import {NOISE, ORB_LIGHT, SHARED_PARS, WATER} from './glsl';
import {patchOrbShadow} from './shell';
import {U} from './uniforms';

/**
 * Adds world position + the shared water volume (and optionally the orb's sun shadow) to a stock
 * MeshStandard/MeshPhysical material, so it fogs correctly above, below and across the surface.
 */
export function patchWorld<T extends THREE.MeshStandardMaterial>(
  m: T,
  key: string,
  opts: {orbShadow?: boolean; product?: boolean; vertexHead?: string; vertexBody?: string; fragHead?: string; fragColor?: string; fragEmissive?: string} = {},
) {
  m.onBeforeCompile = (shader) => {
    Object.assign(shader.uniforms, U);
    shader.vertexShader = shader.vertexShader
      .replace('#include <common>', `#include <common>\nvarying vec3 vWorldPos;\n${SHARED_PARS}\n${opts.vertexHead ?? ''}`)
      .replace('#include <begin_vertex>', `#include <begin_vertex>\n${opts.vertexBody ?? ''}`)
      .replace(
        '#include <project_vertex>',
        `#include <project_vertex>
        {
          vec4 wp4 = vec4(transformed, 1.0);
          #ifdef USE_INSTANCING
          wp4 = instanceMatrix * wp4;
          #endif
          vWorldPos = (modelMatrix * wp4).xyz;
        }`,
      );
    let f = shader.fragmentShader
      .replace('#include <common>', `#include <common>\nvarying vec3 vWorldPos;\n${SHARED_PARS}\n${NOISE}\n${WATER}\n${ORB_LIGHT}\n${opts.fragHead ?? ''}`)
      .replace('#include <color_fragment>', `#include <color_fragment>\n${opts.fragColor ?? ''}`)
      .replace('#include <emissivemap_fragment>', `#include <emissivemap_fragment>\n${opts.fragEmissive ?? ''}`)
      .replace(
        '#include <opaque_fragment>',
        opts.product
          ? 'outgoingLight = mix(waterVolume(outgoingLight, vWorldPos), outgoingLight, uProduct);\n#include <opaque_fragment>'
          : 'outgoingLight = waterVolume(outgoingLight, vWorldPos);\n#include <opaque_fragment>',
      );
    if (opts.orbShadow) f = patchOrbShadow(f);
    shader.fragmentShader = f;
  };
  m.customProgramCacheKey = () => `etale-${key}`;
  return m;
}
```

## File: `src/engine/orb.ts`

```ts
import * as THREE from 'three';
import {NOISE, SHARED_PARS, SKY, WATER} from './glsl';
import {patchWorld} from './materials';
import {LIQUID_SIGMA, PAL} from './palette';
import {U} from './uniforms';
import {col} from './util';

/** World radius of the crystal orb. */
export const ORB_R = 0.5;
/** Cavity (inside the thick crystal) in orb-unit space: offset up so the base glass is heavy. */
const CAVITY_C = 0.07;
const CAVITY_R = 0.8;
/** Liquid level above the cavity centre, in orb units (≈ two-thirds full). */
const FILL_H = 0.25;

export const LAYER_ORB = 3;
export const LAYER_MIRROR = 2;

/** Etched wordmark for the front of the orb: R = mask. */
export async function makeEngraving(brand: string, sub: string) {
  const W = 1024;
  const H = 512;
  const c = document.createElement('canvas');
  c.width = W;
  c.height = H;
  const g = c.getContext('2d')!;
  try {
    await Promise.all([document.fonts.load('500 150px "Bodoni Moda Variable"'), document.fonts.load('500 30px "IBM Plex Mono"')]);
  } catch {
    // fall back to the serif stack below
  }
  g.fillStyle = '#000';
  g.fillRect(0, 0, W, H);
  g.fillStyle = '#fff';
  g.textAlign = 'center';
  g.textBaseline = 'alphabetic';
  const ctx = g as CanvasRenderingContext2D & {letterSpacing?: string};
  ctx.letterSpacing = '30px';
  g.font = '500 150px "Bodoni Moda Variable", "Didot", "Bodoni 72", serif';
  g.fillText(brand, W / 2 + 15, 268);
  g.fillRect(W / 2 - 150, 318, 300, 3);
  ctx.letterSpacing = '9px';
  g.font = '500 30px "IBM Plex Mono", ui-monospace, monospace';
  g.fillText(sub, W / 2 + 4, 380);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.NoColorSpace;
  t.anisotropy = 8;
  t.generateMipmaps = true;
  t.minFilter = THREE.LinearMipmapLinearFilter;
  return t;
}

const ORB_VERT = /* glsl */ `
varying vec3 vWorld;
void main() {
  vec4 w = modelMatrix * vec4(position, 1.0);
  vWorld = w.xyz;
  gl_Position = projectionMatrix * viewMatrix * w;
}
`;

const ORB_FRAG = /* glsl */ `
uniform sampler2D uBg;
uniform sampler2D uBgDepth;
uniform vec2 uRes;
uniform mat4 uViewProj;
uniform mat4 uInvViewProj;
uniform mat4 uOrbMat;
uniform mat4 uOrbInv;
uniform float uR;
uniform vec3 uUp;
uniform float uFillH;
uniform vec3 uLiquidSigma;
uniform sampler2D uEngrave;
uniform float uEngraveOn;
uniform float uBgOn;
uniform int uSteps;
uniform int uBounces;
uniform float uGlow;
varying vec3 vWorld;
${SHARED_PARS}
${NOISE}
${SKY}
${WATER}

const vec3 CC = vec3(0.0, ${CAVITY_C.toFixed(3)}, 0.0);
const float RC = ${CAVITY_R.toFixed(3)};

vec2 sph(vec3 ro, vec3 rd, vec3 c, float r) {
  vec3 oc = ro - c;
  float b = dot(oc, rd);
  float k = dot(oc, oc) - r * r;
  float h = b * b - k;
  if (h < 0.0) return vec2(-1.0);
  h = sqrt(h);
  return vec2(-b - h, -b + h);
}
float side(vec3 p) { return dot(p - CC, uUp) - uFillH; }

// what a ray leaving the orb at P (world) along D would see if it misses everything on screen.
// One return and one call of each helper: the D3D compiler inlines every call site.
vec3 envAt(vec3 P, vec3 D) {
  bool sub = P.y < 0.0;
  vec3 sd = sub ? normalize(vec3(D.x * 0.75, max(D.y, 0.02), D.z * 0.75)) : vec3(D.x, abs(D.y), D.z);
  vec3 sky = skyColor(sd);
  vec3 st = studio(D);
  vec3 res;
  if (sub) {
    float up = step(0.0, D.y);
    float win = up * smoothstep(0.6, 0.72, D.y);   // Snell's window
    res = mix(inScatter(P, D) * (1.0 + 0.6 * up), sky * 0.8, win) + st * 0.85;   // studio lights stay on underwater
  } else if (D.y < 0.0) {
    float fr = 0.02 + 0.98 * pow(1.0 - min(-D.y, 1.0), 5.0);
    res = mix(uScatterShallow * 0.35, sky, fr) + st * 0.15;
  } else {
    res = sky + st;
  }
  return res;
}

vec3 look(vec3 P, vec3 D) {
  float valid = uBgOn;
  vec3 q = P + D * 2.5;
  vec4 c = uViewProj * vec4(q, 1.0);
  vec2 uv = c.xy / max(c.w, 1e-3) * 0.5 + 0.5;
  if (c.w > 0.02 && uv.x > 0.0 && uv.y > 0.0 && uv.x < 1.0 && uv.y < 1.0) {
    float z = textureLod(uBgDepth, uv, 0.0).r;
    vec4 w = uInvViewProj * vec4(uv * 2.0 - 1.0, z * 2.0 - 1.0, 1.0);
    vec3 S = w.xyz / w.w;
    float L = clamp(distance(P, S), 0.15, 80.0);
    c = uViewProj * vec4(P + D * L, 1.0);
    uv = c.xy / max(c.w, 1e-3) * 0.5 + 0.5;
  }
  valid *= step(0.02, c.w);
  vec2 e = smoothstep(vec2(0.0), vec2(0.05), uv) * smoothstep(vec2(0.0), vec2(0.05), 1.0 - uv);
  vec3 bg = textureLod(uBg, clamp(uv, 0.001, 0.999), 0.0).rgb;
  return mix(envAt(P, D), bg, e.x * e.y * valid);
}

// glass → (cavity: liquid / air, with the meniscus) → glass → air. Orb-unit space, outer radius 1.
vec3 traceRay(vec3 p, vec3 d, float ior, out vec3 dOut, out vec3 trans) {
  trans = vec3(1.0);
  vec2 hc = sph(p, d, CC, RC);
  if (hc.x > 1e-4) {
    p += d * hc.x;
    vec3 n = normalize(p - CC);
    bool liq = side(p) < 0.0;
    vec3 dc = refract(d, n, ior / (liq ? 1.36 : 1.0));
    if (dot(dc, dc) < 1e-6) {
      d = reflect(d, n);
    } else {
      d = dc;
      for (int k = 0; k < uBounces; k++) {
        float tEx = sph(p, d, CC, RC).y;
        float dn = dot(d, uUp);
        float tPl = abs(dn) > 1e-5 ? -side(p) / dn : -1.0;
        if (tPl > 1e-4 && tPl < tEx) {
          if (liq) trans *= exp(-uLiquidSigma * tPl);
          p += d * tPl;
          vec3 nn = liq ? -uUp : uUp;
          vec3 d2 = refract(d, nn, liq ? 1.36 : 1.0 / 1.36);
          if (dot(d2, d2) < 1e-6) d = reflect(d, nn);
          else { d = d2; liq = !liq; }
          p += d * 1e-4;
          continue;
        }
        if (liq) trans *= exp(-uLiquidSigma * tEx);
        p += d * tEx;
        break;
      }
      vec3 nx = -normalize(p - CC);
      vec3 dg = refract(d, nx, (side(p) < 0.0 ? 1.36 : 1.0) / ior);
      d = dot(dg, dg) < 1e-6 ? reflect(d, nx) : dg;
    }
  }
  float tO = sph(p, d, vec3(0.0), 1.0).y;
  p += d * max(tO, 0.0);
  vec3 no = -p;
  vec3 da = refract(d, no, ior);
  if (dot(da, da) < 1e-6) {
    d = reflect(d, no);
    tO = sph(p, d, vec3(0.0), 1.0).y;
    p += d * max(tO, 0.0);
    no = -p;
    da = refract(d, no, ior);
    if (dot(da, da) < 1e-6) da = reflect(d, no);
  }
  dOut = da;
  return p;
}

void main() {
  vec3 rdW = normalize(vWorld - cameraPosition);
  vec3 ro = (uOrbInv * vec4(cameraPosition, 1.0)).xyz / uR;
  vec3 rd = normalize(mat3(uOrbInv) * rdW);
  // analytic silhouette: distance of the ray from the centre, in pixels, gives the edge coverage
  float tc = -dot(ro, rd);
  float miss = length(ro + rd * tc);
  float cover = clamp((1.0 - miss) / max(fwidth(miss), 1e-5) + 0.5, 0.0, 1.0);
  if (cover <= 0.0) discard;
  vec2 h = sph(ro, rd, vec3(0.0), 0.9995);
  vec3 p0 = h.x > 0.0 ? ro + rd * h.x : normalize(ro + rd * tc) * 0.9995;
  vec3 n0 = normalize(p0);
  vec3 P0W = (uOrbMat * vec4(p0 * uR, 1.0)).xyz;
  vec3 nW = normalize(mat3(uOrbMat) * n0);
  float cosi = clamp(dot(-rd, n0), 0.0, 1.0);

  // passes 0–2: refraction per channel (dispersion); pass 3: the reflection. One loop, so traceRay() and
  // look() each have a single call site (uSteps is a uniform: the D3D compiler can't unroll it).
  vec3 rW = reflect(rdW, nW);
  vec3 refr = vec3(0.0);
  vec3 refl = vec3(0.0);
  for (int c = 0; c < uSteps; c++) {
    vec3 PW = P0W;
    vec3 DW = rW;
    vec3 trans = vec3(1.0);
    if (c < 3) {
      float ior = c == 0 ? 1.508 : (c == 1 ? 1.52 : 1.537);
      vec3 d1 = refract(rd, n0, 1.0 / ior);
      vec3 dOut;
      vec3 pe = traceRay(p0 + d1 * 1e-4, d1, ior, dOut, trans);
      PW = (uOrbMat * vec4(pe * uR, 1.0)).xyz;
      DW = normalize(mat3(uOrbMat) * dOut);
    }
    vec3 L = look(PW, DW) * trans;
    // light scattered inside the champagne: the juice reads as a lit body, not just a filter
    // light scattered in the champagne grows with the path through it: pale in the middle, deep amber at the edges
    L += uLiquidTint * uGlow * (1.0 - trans.b) * 1.35;
    if (c == 0) refr.r = L.r;
    else if (c == 1) refr.g = L.g;
    else if (c == 2) refr.b = L.b;
    else refl = L;
  }

  float F = 0.043 + 0.957 * pow(1.0 - cosi, 5.0);
  float sd = max(dot(rW, uSunW), 0.0);
  vec3 spec = uSunCol * (pow(sd, 1600.0) * 60.0 + pow(sd, 140.0) * 0.9) * (P0W.y > 0.0 ? 1.0 : 0.25);
  vec3 c = refr * (1.0 - F) + refl * F + spec;
  // product lighting: the studio softboxes always print on the glass (window highlights + a bright rim)
  c += studio(rW) * mix(0.16, 0.9, F);
  c += vec3(0.75, 0.82, 0.95) * pow(1.0 - cosi, 3.0) * 0.18;

  // etched wordmark: frosted floor + light catching the bevelled edges
  float lon = atan(p0.x, p0.z);
  float lat = asin(clamp(p0.y, -1.0, 1.0));
  vec2 euv = vec2(lon / 1.24 + 0.5, (lat + 0.02) / 0.62 + 0.5);
  if (uEngraveOn > 0.0 && euv.x > 0.0 && euv.x < 1.0 && euv.y > 0.0 && euv.y < 1.0) {
    float em = texture2D(uEngrave, euv).r;
    if (em > 0.002) {
      vec2 px = 1.0 / vec2(1024.0, 512.0);
      float gx = texture2D(uEngrave, euv + vec2(px.x * 1.5, 0.0)).r - texture2D(uEngrave, euv - vec2(px.x * 1.5, 0.0)).r;
      float gy = texture2D(uEngrave, euv + vec2(0.0, px.y * 1.5)).r - texture2D(uEngrave, euv - vec2(0.0, px.y * 1.5)).r;
      vec2 suv = gl_FragCoord.xy / uRes;
      vec3 soft = (textureLod(uBg, suv + vec2(4.0, 3.0) / uRes, 0.0).rgb + textureLod(uBg, suv - vec2(3.0, 4.0) / uRes, 0.0).rgb
                 + textureLod(uBg, suv + vec2(-4.0, 3.0) / uRes, 0.0).rgb + textureLod(uBg, suv + vec2(3.0, -4.0) / uRes, 0.0).rgb) * 0.25;
      soft = mix(refl, soft, uBgOn);
      float l = dot(soft, vec3(0.2126, 0.7152, 0.0722));
      vec3 frost = mix(soft, vec3(l), 0.5) * 0.55 + vec3(0.3, 0.31, 0.33) * (0.55 + 0.45 * uGlow / 0.35) + refl * 0.1;
      c = mix(c, frost, em * 0.86);
      float edge = clamp(length(vec2(gx, gy)) * 1.4, 0.0, 1.0);
      c += (uSunCol * 0.05 + vec3(0.18)) * edge * (0.4 + 0.6 * max(dot(nW, normalize(vec3(-0.4, 0.6, 0.6))), 0.0));
    }
  }
  // product lighting: in the shop the flacon keeps its own colours instead of the sea's
  c = mix(waterVolume(c, P0W), c, uProduct);
  gl_FragColor = vec4(c, cover);
}
`;

export class Orb {
  readonly group = new THREE.Group();
  readonly mesh: THREE.Mesh;
  readonly proxy: THREE.Mesh;
  readonly cap: THREE.Mesh;
  readonly collar: THREE.Mesh;
  readonly uniforms: Record<string, THREE.IUniform>;
  /** liquid "up" in orb space with a damped spring → the champagne sloshes when the orb turns */
  private up = new THREE.Vector3(0, 1, 0);
  private upVel = new THREE.Vector3();
  private inv = new THREE.Matrix4();
  private tmp = new THREE.Vector3();

  constructor(engraving: THREE.Texture) {
    this.uniforms = {
      ...U,
      uBg: {value: null},
      uBgDepth: {value: null},
      uRes: {value: new THREE.Vector2(1, 1)},
      uViewProj: {value: new THREE.Matrix4()},
      uInvViewProj: {value: new THREE.Matrix4()},
      uOrbMat: {value: new THREE.Matrix4()},
      uOrbInv: {value: new THREE.Matrix4()},
      uR: {value: ORB_R},
      uUp: {value: new THREE.Vector3(0, 1, 0)},
      uFillH: {value: FILL_H},
      uLiquidSigma: {value: new THREE.Vector3(...LIQUID_SIGMA)},
      uEngrave: {value: engraving},
      uEngraveOn: {value: 1},
      uBgOn: {value: 1},
      uSteps: {value: 4},
      uGlow: {value: 0.35},
      uBounces: {value: 3},
    };
    // rasterised a touch larger than the glass: the shader finds the true silhouette and anti-aliases it
    const mat = new THREE.ShaderMaterial({uniforms: this.uniforms, vertexShader: ORB_VERT, fragmentShader: ORB_FRAG, transparent: true, depthWrite: true});
    this.mesh = new THREE.Mesh(new THREE.SphereGeometry(ORB_R * 1.035, 96, 64), mat);
    this.mesh.layers.set(LAYER_ORB);
    this.mesh.frustumCulled = false;

    // reflection stand-in (mirror passes only): dark polished glass with a champagne core
    const proxyMat = patchWorld(
      new THREE.MeshPhysicalMaterial({color: col('#4a5566'), roughness: 0.05, metalness: 0.2, clearcoat: 1, envMapIntensity: 1.6}),
      'orb-proxy',
      {fragEmissive: `totalEmissiveRadiance += uLiquidTint * 0.08 * pow(max(dot(normal, vec3(0.0, 0.0, 1.0)), 0.0), 2.0);`},
    );
    this.proxy = new THREE.Mesh(new THREE.SphereGeometry(ORB_R, 48, 32), proxyMat);
    this.proxy.layers.set(LAYER_MIRROR);

    const gold = patchWorld(
      new THREE.MeshPhysicalMaterial({color: col(PAL.gold), metalness: 1, roughness: 0.26, clearcoat: 0.4, clearcoatRoughness: 0.15, envMapIntensity: 1.25}),
      'gold',
      {orbShadow: false, product: true},
    );
    this.collar = new THREE.Mesh(this.collarGeo(), gold);
    this.cap = new THREE.Mesh(this.capGeo(), gold);
    for (const m of [this.collar, this.cap]) {
      m.castShadow = true;
      m.receiveShadow = true;
      // drawn with the flacon (after the shop card is painted into the scene), and in reflections
      m.layers.set(LAYER_ORB);
      m.layers.enable(LAYER_MIRROR);
    }
    this.group.add(this.mesh, this.proxy, this.collar, this.cap);
  }

  private collarGeo() {
    const R = ORB_R;
    const base = Math.sqrt(R * R - 0.14 * 0.14) - 0.012;
    const pts = [
      [0, base - 0.02],
      [0.142, base - 0.02],
      [0.148, base - 0.008],
      [0.148, base + 0.012],
      [0.141, base + 0.02],
      [0.12, base + 0.024],
      [0.116, base + 0.032],
      [0.116, base + 0.1],
      [0.121, base + 0.104],
      [0.121, base + 0.112],
      [0.0, base + 0.112],
    ].map(([x, y]) => new THREE.Vector2(x, y));
    return new THREE.LatheGeometry(pts, 96);
  }

  /** fluted cap: 34 flutes echo the shell's ribs */
  private capGeo() {
    const R = ORB_R;
    const y0 = Math.sqrt(R * R - 0.14 * 0.14) - 0.012 + 0.112;
    const h = 0.25;
    const r = 0.196;
    const prof: [number, number][] = [
      [0, y0],
      [r * 0.92, y0],
      [r, y0 + 0.008],
      [r, y0 + h - 0.03],
      [r * 0.985, y0 + h - 0.012],
      [r * 0.94, y0 + h - 0.002],
      [r * 0.82, y0 + h],
      [0, y0 + h],
    ];
    const g = new THREE.LatheGeometry(
      prof.map(([x, y]) => new THREE.Vector2(x, y)),
      204,
    );
    const p = g.getAttribute('position') as THREE.BufferAttribute;
    for (let i = 0; i < p.count; i++) {
      const x = p.getX(i);
      const z = p.getZ(i);
      const y = p.getY(i);
      const rr = Math.hypot(x, z);
      if (rr < r * 0.95 || y < y0 + 0.004 || y > y0 + h - 0.006) continue;
      const a = Math.atan2(z, x);
      const fl = Math.pow(Math.abs(Math.cos(a * 17)), 0.6);
      const k = 1 - 0.022 * (1 - fl);
      p.setXYZ(i, x * k, y, z * k);
    }
    g.computeVertexNormals();
    return g;
  }

  /** call after the group's world matrix is current */
  update(camera: THREE.Camera, bg: THREE.Texture | null, bgDepth: THREE.Texture | null, w: number, h: number, dt: number) {
    const u = this.uniforms;
    this.mesh.updateMatrixWorld();
    u.uOrbMat.value.copy(this.mesh.matrixWorld);
    this.inv.copy(this.mesh.matrixWorld).invert();
    u.uOrbInv.value.copy(this.inv);
    u.uViewProj.value.multiplyMatrices(camera.projectionMatrix, camera.matrixWorldInverse);
    u.uInvViewProj.value.copy(u.uViewProj.value).invert();
    u.uBg.value = bg;
    u.uBgDepth.value = bgDepth;
    u.uBgOn.value = bg ? 1 : 0;
    u.uRes.value.set(w, h);
    // liquid level: world up in orb space, followed by a slightly underdamped spring
    this.tmp.set(0, 1, 0).transformDirection(this.inv);
    const k = 38;
    const c = 7.5;
    const st = Math.min(dt, 1 / 30);
    this.upVel.addScaledVector(this.tmp.clone().sub(this.up), k * st).multiplyScalar(Math.exp(-c * st));
    this.up.addScaledVector(this.upVel, st).normalize();
    u.uUp.value.copy(this.up);
  }

  centerWorld(out: THREE.Vector3) {
    return this.mesh.getWorldPosition(out);
  }
}
```

## File: `src/engine/palette.ts`

```ts
// Every colour in the scene. sRGB hex — THREE.Color converts to the linear working space.
// Palette: deep ultramarine water, pearl-ivory shell with a mother-of-pearl interior, champagne crystal, pale dawn sky.

export const PAL = {
  // sky, by time of day (day = overhead chapters, dusk = horizon chapter)
  zenithDay: '#7f98c4',
  skyDay: '#b9c6dd',
  horizonDay: '#e4e3e4',
  zenithDusk: '#3d4f7c',
  skyDusk: '#9a9fbf',
  horizonDusk: '#f0cfb2',
  sunGlowDay: '#fff4e2',
  sunGlowDusk: '#ffc18a',
  sun: '#fff3e1',

  // water body
  scatterShallow: '#1863b0', // in-scatter colour just under the surface
  scatterDeep: '#020a1c', // in-scatter colour far down
  sand: '#a9b3bf',

  // shell
  ivory: '#ece2d1',
  band: '#d9b38a',
  blush: '#e3b39a',
  nacre: '#eee7e4',
  nacreEdge: '#e1d4ca',
  translucent: '#ffd9b8',

  // flacon
  gold: '#d9c19a',
  liquidTint: '#f4c785', // honey champagne
  card: '#efe5d5', // the shop card: warm pearl, the complement of the sea

  // fish
  fishBelly: '#dfe6ee',
  fishBack: '#1d3a6b',

  // lights
  sunLight: '#fff1de',
  fillLight: '#cfdcff',
} as const;

/** Absorption per world unit (r, g, b): keeps blue the longest → ultramarine depth. */
export const WATER_SIGMA: [number, number, number] = [0.62, 0.19, 0.095];
/** Champagne liquid absorption per orb-radius unit. */
export const LIQUID_SIGMA: [number, number, number] = [0.08, 0.36, 1.15];

/** Sun azimuth: from the back-left of the shell (−x, −z), so overhead shadows fall down-right on screen. */
export const SUN_AZIMUTH = 35; // degrees from −z toward −x
```

## File: `src/engine/particles.ts`

```ts
import * as THREE from 'three';
import {SHARED_PARS, WATER} from './glsl';
import {U} from './uniforms';
import {rng} from './util';

export const LAYER_FX = 4;

const SNOW_N = 1800;
const SNOW_BOX = new THREE.Vector3(16, 9, 16);

const SNOW_VERT = /* glsl */ `
${SHARED_PARS}
${WATER}
attribute vec4 aSeed;
uniform vec3 uBox;
uniform float uPx;
uniform float uOn;
varying float vA;
varying vec3 vCol;
void main() {
  vec3 drift = vec3(sin(uTime * 0.05 + aSeed.w * 6.0) * 0.3, -0.04 - 0.05 * aSeed.w, 0.06) * uTime;
  vec3 p = aSeed.xyz * uBox + drift;
  // wrap into a box that travels with the camera (an endless field)
  vec3 c = uCamW - uBox * 0.5;
  p = c + mod(p - c, uBox);
  p.y = min(p.y, -0.15);
  vec4 mv = viewMatrix * vec4(p, 1.0);
  gl_Position = projectionMatrix * mv;
  float d = -mv.z;
  gl_PointSize = clamp(uPx * (0.012 + 0.012 * aSeed.w) / max(d, 0.1), 1.0, 9.0);
  float near = smoothstep(0.4, 1.4, d);
  float sub = smoothstep(0.0, -0.4, p.y);
  vec3 lit = vec3(0.55, 0.7, 0.85) * (0.6 + 0.8 * exp(p.y * 0.25));
  vCol = waterVolume(lit, p);
  vA = uOn * near * sub * (0.35 + 0.45 * aSeed.w);
}
`;

const SNOW_FRAG = /* glsl */ `
varying float vA;
varying vec3 vCol;
void main() {
  vec2 q = gl_PointCoord - 0.5;
  float r = length(q);
  float a = smoothstep(0.5, 0.15, r) * vA;
  if (a < 0.004) discard;
  gl_FragColor = vec4(vCol * a, a);
}
`;

const BUB_N = 220;

const BUB_VERT = /* glsl */ `
${SHARED_PARS}
${WATER}
attribute float aSize;
attribute float aLife;
uniform float uPx;
varying float vA;
varying vec3 vTint;
void main() {
  vec4 mv = viewMatrix * vec4(position, 1.0);
  gl_Position = projectionMatrix * mv;
  float d = -mv.z;
  gl_PointSize = clamp(uPx * aSize * 2.0 / max(d, 0.1), 0.0, 64.0);
  vA = aLife * smoothstep(0.0, -0.05, position.y);
  vTint = waterVolume(vec3(0.85, 0.93, 1.0) * 1.6, position);
}
`;

const BUB_FRAG = /* glsl */ `
varying float vA;
varying vec3 vTint;
void main() {
  vec2 q = gl_PointCoord - 0.5;
  float r = length(q) * 2.0;
  if (r > 1.0 || vA < 0.003) discard;
  float rim = smoothstep(0.62, 0.95, r) * smoothstep(1.0, 0.92, r);
  float hl = smoothstep(0.28, 0.0, length(q - vec2(-0.16, -0.16)));
  float a = (rim * 0.85 + hl * 0.9 + 0.06) * vA;
  gl_FragColor = vec4(vTint * a, a);
}
`;

const blend = {
  transparent: true,
  depthWrite: false,
  blending: THREE.CustomBlending,
  blendSrc: THREE.OneFactor,
  blendDst: THREE.OneMinusSrcAlphaFactor,
} as const;

export class Particles {
  readonly snow: THREE.Points;
  readonly bubbles: THREE.Points;
  private snowMat: THREE.ShaderMaterial;
  private bubMat: THREE.ShaderMaterial;
  private bp = new Float32Array(BUB_N * 3);
  private bv = new Float32Array(BUB_N * 3);
  private bs = new Float32Array(BUB_N);
  private bl = new Float32Array(BUB_N);
  private age = new Float32Array(BUB_N);
  private next = 0;
  private r = rng(5);
  private trickle = 0;

  constructor() {
    const r = rng(3);
    const seed = new Float32Array(SNOW_N * 4);
    for (let i = 0; i < SNOW_N * 4; i++) seed[i] = r();
    const sg = new THREE.BufferGeometry();
    sg.setAttribute('position', new THREE.BufferAttribute(new Float32Array(SNOW_N * 3), 3));
    sg.setAttribute('aSeed', new THREE.BufferAttribute(seed, 4));
    this.snowMat = new THREE.ShaderMaterial({
      uniforms: {...U, uBox: {value: SNOW_BOX}, uPx: {value: 800}, uOn: {value: 0}},
      vertexShader: SNOW_VERT,
      fragmentShader: SNOW_FRAG,
      ...blend,
    });
    this.snow = new THREE.Points(sg, this.snowMat);
    this.snow.frustumCulled = false;
    this.snow.layers.set(LAYER_FX);

    const bg = new THREE.BufferGeometry();
    bg.setAttribute('position', new THREE.BufferAttribute(this.bp, 3).setUsage(THREE.DynamicDrawUsage));
    bg.setAttribute('aSize', new THREE.BufferAttribute(this.bs, 1).setUsage(THREE.DynamicDrawUsage));
    bg.setAttribute('aLife', new THREE.BufferAttribute(this.bl, 1).setUsage(THREE.DynamicDrawUsage));
    this.bubMat = new THREE.ShaderMaterial({uniforms: {...U, uPx: {value: 800}}, vertexShader: BUB_VERT, fragmentShader: BUB_FRAG, ...blend});
    this.bubbles = new THREE.Points(bg, this.bubMat);
    this.bubbles.frustumCulled = false;
    this.bubbles.layers.set(LAYER_FX);
  }

  /** pixels per world unit at distance 1 (for point sizes) */
  setPixelScale(px: number) {
    this.snowMat.uniforms.uPx.value = px;
    this.bubMat.uniforms.uPx.value = px;
  }

  burst(at: THREE.Vector3, n: number, spread: number) {
    for (let k = 0; k < n; k++) this.spawn(at, spread, 0.012 + this.r() * 0.05);
  }

  private spawn(at: THREE.Vector3, spread: number, size: number) {
    const i = this.next;
    this.next = (this.next + 1) % BUB_N;
    const r = this.r;
    const a = r() * Math.PI * 2;
    const rr = Math.sqrt(r()) * spread;
    this.bp[i * 3] = at.x + Math.cos(a) * rr;
    this.bp[i * 3 + 1] = at.y + (r() - 0.5) * spread * 0.8;
    this.bp[i * 3 + 2] = at.z + Math.sin(a) * rr;
    this.bv[i * 3] = (r() - 0.5) * 0.25;
    this.bv[i * 3 + 1] = 0.25 + size * 9 + r() * 0.2;
    this.bv[i * 3 + 2] = (r() - 0.5) * 0.25;
    this.bs[i] = size;
    this.bl[i] = 1;
    this.age[i] = r() * 10;
  }

  update(dt: number, under: number, orbTop: THREE.Vector3 | null) {
    dt = Math.min(dt, 1 / 30);
    this.snowMat.uniforms.uOn.value = under;
    this.snow.visible = under > 0.001;
    // a fine trickle of bubbles from the orb's cap while it's submerged
    if (orbTop && orbTop.y < -0.1) {
      this.trickle += dt * 3.2;
      while (this.trickle > 1) {
        this.trickle -= 1;
        this.spawn(orbTop, 0.05, 0.006 + this.r() * 0.012);
      }
    }
    let alive = false;
    for (let i = 0; i < BUB_N; i++) {
      if (this.bl[i] <= 0) continue;
      alive = true;
      this.age[i] += dt;
      const ix = i * 3;
      const wob = Math.sin(this.age[i] * 9 + i) * 0.22;
      this.bv[ix] += (wob - this.bv[ix]) * dt * 2.5;
      this.bv[ix + 2] += (Math.cos(this.age[i] * 7.3 + i) * 0.18 - this.bv[ix + 2]) * dt * 2.5;
      this.bp[ix] += this.bv[ix] * dt;
      this.bp[ix + 1] += this.bv[ix + 1] * dt;
      this.bp[ix + 2] += this.bv[ix + 2] * dt;
      if (this.bp[ix + 1] > -0.02) this.bl[i] = Math.max(0, this.bl[i] - dt * 6);
    }
    this.bubbles.visible = alive;
    const g = this.bubbles.geometry;
    (g.getAttribute('position') as THREE.BufferAttribute).needsUpdate = true;
    (g.getAttribute('aSize') as THREE.BufferAttribute).needsUpdate = true;
    (g.getAttribute('aLife') as THREE.BufferAttribute).needsUpdate = true;
  }
}
```

## File: `src/engine/post.ts`

```ts
import * as THREE from 'three';
import {FULLSCREEN_VERT, NOISE, SHARED_PARS, SWELL, WATER} from './glsl';
import {U} from './uniforms';

const SHAFT_FRAG = /* glsl */ `
uniform sampler2D tDepth;
uniform mat4 uInvViewProj;
uniform float uShaftK;
varying vec2 vUv;
${SHARED_PARS}
${NOISE}
${WATER}
float ign(vec2 p) { return fract(52.9829189 * fract(dot(p, vec2(0.06711056, 0.00583715)))); }
void main() {
  vec2 ndc = vUv * 2.0 - 1.0;
  float z = texture2D(tDepth, vUv).r;
  vec4 b = uInvViewProj * vec4(ndc, z * 2.0 - 1.0, 1.0);
  b.xyz /= b.w;
  vec3 dir = normalize(b.xyz - uCamW);
  float t0 = uPortT;
  float t1 = min(distance(uCamW, b.xyz), 22.0);
  vec3 col = vec3(0.0);
  if (t1 > t0 && uShaftK > 0.0) {
    float y0 = uCamW.y + dir.y * t0;
    float y1 = uCamW.y + dir.y * t1;
    bool wet = !(y0 >= 0.0 && y1 >= 0.0);
    if (wet) {
      if (y0 >= 0.0) t0 = -uCamW.y / dir.y;
      if (y1 >= 0.0) t1 = -uCamW.y / dir.y;
      float stepL = (t1 - t0) / 20.0;
      float j = ign(gl_FragCoord.xy);
      vec3 Lw = uLightW;
      vec3 acc = vec3(0.0);
      for (int i = 0; i < 20; i++) {
        float t = t0 + (float(i) + j) * stepL;
        vec3 X = uCamW + dir * t;
        float dep = max(-X.y, 0.0);
        vec2 e = X.xz + Lw.xz * (dep / Lw.y);
        vec2 cuv = (e - uCausticRegion.xy) / uCausticRegion.z;
        float inside = step(0.0, cuv.x) * step(0.0, cuv.y) * step(cuv.x, 1.0) * step(cuv.y, 1.0);
        float fb = 0.5 + 1.1 * vnoise(e * 0.8 + uTime * 0.05) * vnoise(e * 0.31 - uTime * 0.03);
        float c = mix(fb, textureLod(uCaustic, cuv, 3.5).g, inside);
        c = pow(max(c, 0.0), 2.4);
        acc += c * exp(-uSigma * (dep / Lw.y + t * uClarity));
      }
      float mu = dot(dir, Lw);
      float g = 0.62;
      float hg = (1.0 - g * g) / pow(1.0 + g * g - 2.0 * g * mu, 1.5) / 12.566;
      col = acc * stepL * (hg + 0.015) * uSunCol * uShaftK;
    }
  }
  gl_FragColor = vec4(col, 1.0);
}
`;

const DOWN_FRAG = /* glsl */ `
uniform sampler2D tSrc;
uniform vec2 uTexel;
uniform float uPrefilter;
uniform float uThreshold;
uniform float uKnee;
varying vec2 vUv;
vec3 s(vec2 o) { return texture2D(tSrc, vUv + o * uTexel).rgb; }
void main() {
  vec3 a = s(vec2(-2.0, 2.0)), b = s(vec2(0.0, 2.0)), c = s(vec2(2.0, 2.0));
  vec3 d = s(vec2(-2.0, 0.0)), e = s(vec2(0.0)), f = s(vec2(2.0, 0.0));
  vec3 g = s(vec2(-2.0, -2.0)), h = s(vec2(0.0, -2.0)), i = s(vec2(2.0, -2.0));
  vec3 j = s(vec2(-1.0, 1.0)), k = s(vec2(1.0, 1.0)), l = s(vec2(-1.0, -1.0)), m = s(vec2(1.0, -1.0));
  vec3 col = e * 0.125 + (a + c + g + i) * 0.03125 + (b + d + f + h) * 0.0625 + (j + k + l + m) * 0.125;
  if (uPrefilter > 0.5) {
    col = min(col, vec3(30.0));
    float br = max(col.r, max(col.g, col.b));
    float rq = clamp(br - uThreshold + uKnee, 0.0, 2.0 * uKnee);
    rq = rq * rq / (4.0 * uKnee + 1e-4);
    col *= max(rq, br - uThreshold) / max(br, 1e-4);
  }
  gl_FragColor = vec4(col, 1.0);
}
`;

const UP_FRAG = /* glsl */ `
uniform sampler2D tSrc;
uniform vec2 uTexel;
uniform float uScatter;
varying vec2 vUv;
vec3 s(vec2 o) { return texture2D(tSrc, vUv + o * uTexel).rgb; }
void main() {
  vec3 c = s(vec2(-1.0, 1.0)) + 2.0 * s(vec2(0.0, 1.0)) + s(vec2(1.0, 1.0))
         + 2.0 * s(vec2(-1.0, 0.0)) + 4.0 * s(vec2(0.0)) + 2.0 * s(vec2(1.0, 0.0))
         + s(vec2(-1.0, -1.0)) + 2.0 * s(vec2(0.0, -1.0)) + s(vec2(1.0, -1.0));
  gl_FragColor = vec4(c / 16.0 * uScatter, 1.0);
}
`;

const FINAL_FRAG = /* glsl */ `
uniform sampler2D tHdr;
uniform sampler2D tBloom;
uniform sampler2D tShafts;
uniform vec2 uRes;
uniform float uBloom;
uniform float uExposure;
uniform mat4 uInvViewProj;
uniform float uPortOn;
uniform float uVig;
uniform float uGrain;
uniform float uCopyShade;
uniform float uFade;       // 0 = black/pearl intro veil
uniform vec3 uFadeCol;
varying vec2 vUv;
${SHARED_PARS}
${NOISE}
${SWELL}

float sdRR(vec2 p, vec2 b, float r) {
  vec2 q = abs(p) - b + r;
  return length(max(q, 0.0)) + min(max(q.x, q.y), 0.0) - r;
}
vec3 neutralTM(vec3 c) {
  const float sc = 0.76;
  const float ds = 0.15;
  float x = min(c.r, min(c.g, c.b));
  float off = x < 0.08 ? x - 6.25 * x * x : 0.04;
  c -= off;
  float peak = max(c.r, max(c.g, c.b));
  if (peak < sc) return c;
  float d = 1.0 - sc;
  float np = 1.0 - d * d / (peak + d - sc);
  c *= np / peak;
  float g = 1.0 - 1.0 / (ds * (peak - np) + 1.0);
  return mix(c, vec3(np), g);
}
vec3 toSRGB(vec3 c) {
  c = clamp(c, 0.0, 1.0);
  return mix(c * 12.92, 1.055 * pow(c, vec3(1.0 / 2.4)) - 0.055, step(0.0031308, c));
}
vec3 scene(vec2 uv) {
  vec3 c = texture2D(tHdr, uv).rgb;
  vec2 tx = 1.0 / uRes;
  vec3 sh = (texture2D(tShafts, uv + tx * vec2(1.5, 0.5)).rgb + texture2D(tShafts, uv - tx * vec2(1.5, 0.5)).rgb
           + texture2D(tShafts, uv + tx * vec2(-0.5, 1.5)).rgb + texture2D(tShafts, uv - tx * vec2(-0.5, 1.5)).rgb) * 0.25;
  return c + sh + texture2D(tBloom, uv).rgb * uBloom;
}
void main() {
  vec2 uv = vUv;
  vec2 px = vUv * uRes;
  float k = uRes.y / 900.0;
  float line = 0.0;
  float lineHi = 0.0;
  // ---- dome-port waterline (over-under shot)
  if (uPortOn > 0.001) {
    vec2 ndc = vUv * 2.0 - 1.0;
    vec4 a = uInvViewProj * vec4(ndc, -1.0, 1.0);
    vec4 b = uInvViewProj * vec4(ndc, 1.0, 1.0);
    vec3 dir = normalize(b.xyz / b.w - a.xyz / a.w);
    vec3 Q = uCamW + dir * uPortT;
    float s = Q.y - swell(Q.xz).x * 0.8;
    float band = exp(-pow(s / 0.03, 2.0));
    uv.y += band * 0.007 * sign(s) * uPortOn;
    line = exp(-pow(s / 0.0045, 2.0)) * uPortOn;
    lineHi = exp(-pow((s - 0.009) / 0.003, 2.0)) * uPortOn;
  }
  vec3 col = scene(uv);
  // copy side: a gentle light fall-off where the text sits (left on desktop, bottom on portrait)
  float side = uRes.x > uRes.y ? 1.0 - smoothstep(0.0, 0.52, vUv.x) : 1.0 - smoothstep(0.0, 0.5, vUv.y);
  col *= 1.0 - uCopyShade * 0.3 * side * side;
  col *= 1.0 - line * 0.65;
  col += vec3(0.9, 0.95, 1.0) * lineHi * 0.08;

  col *= uExposure;
  col = neutralTM(col);
  // grade: a touch of contrast, cool shadows, warm highlights
  float l = dot(col, vec3(0.2126, 0.7152, 0.0722));
  col = mix(col, col * col * (3.0 - 2.0 * col), 0.18);
  col += (vec3(-0.004, 0.0, 0.012) * (1.0 - l) + vec3(0.01, 0.004, -0.008) * l);
  vec2 q = (vUv - 0.5) * vec2(uRes.x / uRes.y, 1.0);
  col *= 1.0 - dot(q, q) * uVig;
  col = mix(uFadeCol, col, uFade);
  vec3 o = toSRGB(col);
  float n = hash12(px + fract(uTime * 7.31) * 113.0) - 0.5;
  o += n * uGrain;
  gl_FragColor = vec4(o, 1.0);
}
`;

function rt(w: number, h: number, mip = false) {
  const r = new THREE.WebGLRenderTarget(Math.max(2, w), Math.max(2, h), {
    type: THREE.HalfFloatType,
    depthBuffer: false,
    minFilter: THREE.LinearFilter,
    magFilter: THREE.LinearFilter,
    generateMipmaps: mip,
  });
  return r;
}

export class Post {
  readonly shaftMat: THREE.ShaderMaterial;
  readonly finalMat: THREE.ShaderMaterial;
  private downMat: THREE.ShaderMaterial;
  private upMat: THREE.ShaderMaterial;
  private shaftRT = rt(2, 2);
  private mips: THREE.WebGLRenderTarget[] = [];
  private quad: THREE.Mesh;
  private scene = new THREE.Scene();
  private cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
  shaftsOn = false;

  constructor() {
    this.shaftMat = new THREE.ShaderMaterial({
      uniforms: {...U, tDepth: {value: null}, uInvViewProj: {value: new THREE.Matrix4()}, uShaftK: {value: 0.06}},
      vertexShader: FULLSCREEN_VERT,
      fragmentShader: SHAFT_FRAG,
      depthTest: false,
      depthWrite: false,
    });
    this.downMat = new THREE.ShaderMaterial({
      uniforms: {tSrc: {value: null}, uTexel: {value: new THREE.Vector2()}, uPrefilter: {value: 0}, uThreshold: {value: 1.6}, uKnee: {value: 0.6}},
      vertexShader: FULLSCREEN_VERT,
      fragmentShader: DOWN_FRAG,
      depthTest: false,
      depthWrite: false,
    });
    this.upMat = new THREE.ShaderMaterial({
      uniforms: {tSrc: {value: null}, uTexel: {value: new THREE.Vector2()}, uScatter: {value: 0.82}},
      vertexShader: FULLSCREEN_VERT,
      fragmentShader: UP_FRAG,
      depthTest: false,
      depthWrite: false,
      blending: THREE.AdditiveBlending,
      transparent: true,
    });
    this.finalMat = new THREE.ShaderMaterial({
      uniforms: {
        ...U,
        tHdr: {value: null},
        tBloom: {value: null},
        tShafts: {value: this.shaftRT.texture},
        uRes: {value: new THREE.Vector2(1, 1)},
        uBloom: {value: 0.16},
        uExposure: {value: 1},
        uInvViewProj: {value: new THREE.Matrix4()},
        uPortOn: {value: 0},
        uCopyShade: {value: 0},
        uVig: {value: 0.32},
        uGrain: {value: 0.022},
        uFade: {value: 0},
        uFadeCol: {value: new THREE.Color('#081634')},
      },
      vertexShader: FULLSCREEN_VERT,
      fragmentShader: FINAL_FRAG,
      depthTest: false,
      depthWrite: false,
    });
    this.quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), this.finalMat);
    this.quad.frustumCulled = false;
    this.scene.add(this.quad);
  }

  setSize(w: number, h: number) {
    this.shaftRT.setSize(Math.max(2, Math.round(w / 2)), Math.max(2, Math.round(h / 2)));
    this.mips.forEach((m) => m.dispose());
    this.mips = [];
    let mw = Math.round(w / 2);
    let mh = Math.round(h / 2);
    for (let i = 0; i < 5; i++) {
      this.mips.push(rt(mw, mh));
      mw = Math.max(2, Math.round(mw / 2));
      mh = Math.max(2, Math.round(mh / 2));
    }
    this.finalMat.uniforms.uRes.value.set(w, h);
  }

  private draw(renderer: THREE.WebGLRenderer, mat: THREE.Material, target: THREE.WebGLRenderTarget | null, clear = true) {
    this.quad.material = mat;
    renderer.setRenderTarget(target);
    if (clear) renderer.clear(true, false, false);
    renderer.render(this.scene, this.cam);
  }

  render(renderer: THREE.WebGLRenderer, hdr: THREE.Texture, depth: THREE.Texture, invViewProj: THREE.Matrix4) {
    const prevAuto = renderer.autoClear;
    renderer.autoClear = false;
    // shafts (half res)
    if (this.shaftsOn) {
      this.shaftMat.uniforms.tDepth.value = depth;
      this.shaftMat.uniforms.uInvViewProj.value.copy(invViewProj);
      this.draw(renderer, this.shaftMat, this.shaftRT);
    } else {
      renderer.setRenderTarget(this.shaftRT);
      renderer.setClearColor(0x000000, 1);
      renderer.clear(true, false, false);
    }
    // bloom
    const dm = this.downMat.uniforms;
    let src: THREE.Texture = hdr;
    let sw = this.finalMat.uniforms.uRes.value.x;
    let sh = this.finalMat.uniforms.uRes.value.y;
    this.mips.forEach((m, i) => {
      dm.tSrc.value = src;
      dm.uTexel.value.set(1 / sw, 1 / sh);
      dm.uPrefilter.value = i === 0 ? 1 : 0;
      this.draw(renderer, this.downMat, m);
      src = m.texture;
      sw = m.width;
      sh = m.height;
    });
    const um = this.upMat.uniforms;
    for (let i = this.mips.length - 1; i > 0; i--) {
      um.tSrc.value = this.mips[i].texture;
      um.uTexel.value.set(1 / this.mips[i].width, 1 / this.mips[i].height);
      this.draw(renderer, this.upMat, this.mips[i - 1], false);
    }
    // final
    const f = this.finalMat.uniforms;
    f.tHdr.value = hdr;
    f.tBloom.value = this.mips[0].texture;
    f.uInvViewProj.value.copy(invViewProj);
    this.draw(renderer, this.finalMat, null);
    renderer.autoClear = prevAuto;
  }

  dispose() {
    this.shaftRT.dispose();
    this.mips.forEach((m) => m.dispose());
  }
}
```

## File: `src/engine/ripples.ts`

```ts
import * as THREE from 'three';
import {FULLSCREEN_VERT} from './glsl';

const SIZE = 512;
const MAX_DROPS = 8;

const STEP_FRAG = /* glsl */ `
uniform sampler2D tPrev;
uniform float uTexel;
uniform float uDamp;
uniform vec4 uDrops[${MAX_DROPS}];    // xy = uv, z = radius (uv), w = strength
uniform vec4 uRings[2];               // ring impulse: xy = centre uv, z = radius (uv), w = strength
uniform vec4 uHull;                   // hull ellipse in uv: centre xy, radii zw
uniform float uHullOn;
varying vec2 vUv;
void main() {
  vec4 c = texture2D(tPrev, vUv);
  float h = c.r, v = c.g;
  float avg = (texture2D(tPrev, vUv + vec2(uTexel, 0.0)).r + texture2D(tPrev, vUv - vec2(uTexel, 0.0)).r
             + texture2D(tPrev, vUv + vec2(0.0, uTexel)).r + texture2D(tPrev, vUv - vec2(0.0, uTexel)).r) * 0.25;
  v += (avg - h) * 2.0;
  v *= uDamp;
  h += v;
  for (int i = 0; i < ${MAX_DROPS}; i++) {
    vec4 d = uDrops[i];
    if (d.w == 0.0) continue;
    float r = length(vUv - d.xy) / d.z;
    h += d.w * max(0.0, cos(min(r, 1.0) * 1.5707963)) * step(r, 1.0) * (1.0 - r * r);
  }
  for (int i = 0; i < 2; i++) {
    vec4 g = uRings[i];
    if (g.w == 0.0) continue;
    vec2 q = (vUv - g.xy) / uHull.zw;
    float e = (length(q) - 1.0) * length(uHull.zw) * 0.7;
    h += g.w * exp(-e * e / (g.z * g.z));
  }
  // the floating hull is a wall: rings bounce off it
  if (uHullOn > 0.5) {
    vec2 q = (vUv - uHull.xy) / uHull.zw;
    float inside = 1.0 - smoothstep(0.92, 1.0, length(q));
    h *= 1.0 - inside;
    v *= 1.0 - inside;
  }
  // absorbing border: no reflections from the edge of the simulated patch
  vec2 b = smoothstep(vec2(0.0), vec2(0.06), vUv) * smoothstep(vec2(0.0), vec2(0.06), 1.0 - vUv);
  float keep = mix(0.9, 1.0, b.x * b.y);
  gl_FragColor = vec4(h * keep, v * keep, 0.0, 1.0);
}
`;

/**
 * GPU wave equation on a 512² height field covering a square patch of the sea around the shell.
 * R = height, G = vertical velocity. World mapping lives in U.uRippleRegion.
 */
export class Ripples {
  readonly region: THREE.Vector4; // minX, minZ, size, texel
  private rts: [THREE.WebGLRenderTarget, THREE.WebGLRenderTarget];
  private i = 0;
  private mat: THREE.ShaderMaterial;
  private quad: THREE.Mesh;
  private scene = new THREE.Scene();
  private cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
  private drops: {x: number; z: number; r: number; s: number}[] = [];
  private rings: {r: number; s: number}[] = [];

  constructor(minX: number, minZ: number, size: number) {
    this.region = new THREE.Vector4(minX, minZ, size, 1 / SIZE);
    const opts = {type: THREE.HalfFloatType, format: THREE.RGBAFormat, depthBuffer: false, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter, wrapS: THREE.ClampToEdgeWrapping, wrapT: THREE.ClampToEdgeWrapping};
    this.rts = [new THREE.WebGLRenderTarget(SIZE, SIZE, opts), new THREE.WebGLRenderTarget(SIZE, SIZE, opts)];
    this.mat = new THREE.ShaderMaterial({
      uniforms: {
        tPrev: {value: null},
        uTexel: {value: 1 / SIZE},
        uDamp: {value: 0.993},
        uDrops: {value: Array.from({length: MAX_DROPS}, () => new THREE.Vector4())},
        uRings: {value: [new THREE.Vector4(), new THREE.Vector4()]},
        uHull: {value: new THREE.Vector4(0.5, 0.5, 0.06, 0.06)},
        uHullOn: {value: 1},
      },
      vertexShader: FULLSCREEN_VERT,
      fragmentShader: STEP_FRAG,
      depthTest: false,
      depthWrite: false,
    });
    this.quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), this.mat);
    this.quad.frustumCulled = false;
    this.scene.add(this.quad);
  }

  get texture() {
    return this.rts[this.i].texture;
  }

  /** world-space ellipse of the hull at the waterline */
  setHull(cx: number, cz: number, rx: number, rz: number, on = true) {
    const s = this.region.z;
    this.mat.uniforms.uHull.value.set((cx - this.region.x) / s, (cz - this.region.y) / s, rx / s, rz / s);
    this.mat.uniforms.uHullOn.value = on ? 1 : 0;
  }

  /** a drop at world (x, z): radius in world units, strength ~0.02 (gentle) … 0.2 (splash) */
  drop(x: number, z: number, r: number, s: number) {
    const u = (x - this.region.x) / this.region.z;
    const v = (z - this.region.y) / this.region.z;
    if (u < 0.02 || v < 0.02 || u > 0.98 || v > 0.98) return;
    if (this.drops.length >= MAX_DROPS) this.drops.shift();
    this.drops.push({x: u, z: v, r: r / this.region.z, s});
  }

  /** a ring impulse around the hull (the shell "breathing" as it opens) */
  ring(width: number, s: number) {
    if (this.rings.length >= 2) this.rings.shift();
    this.rings.push({r: width / this.region.z, s});
  }

  step(renderer: THREE.WebGLRenderer, steps = 2) {
    const u = this.mat.uniforms;
    const prevTarget = renderer.getRenderTarget();
    for (let n = 0; n < steps; n++) {
      const dv = u.uDrops.value as THREE.Vector4[];
      dv.forEach((d, k) => {
        const q = n === 0 ? this.drops[k] : undefined;
        if (q) d.set(q.x, q.z, q.r, q.s);
        else d.set(0, 0, 1, 0);
      });
      const rv = u.uRings.value as THREE.Vector4[];
      const hull = u.uHull.value as THREE.Vector4;
      rv.forEach((g, k) => {
        const q = n === 0 ? this.rings[k] : undefined;
        if (q) g.set(hull.x, hull.y, q.r, q.s);
        else g.set(0, 0, 1, 0);
      });
      u.tPrev.value = this.rts[this.i].texture;
      this.i = 1 - this.i;
      renderer.setRenderTarget(this.rts[this.i]);
      renderer.render(this.scene, this.cam);
    }
    this.drops.length = 0;
    this.rings.length = 0;
    renderer.setRenderTarget(prevTarget);
  }

  dispose() {
    this.rts.forEach((r) => r.dispose());
    this.mat.dispose();
  }
}
```

## File: `src/engine/school.ts`

```ts
import * as THREE from 'three';
import {patchWorld} from './materials';
import {PAL} from './palette';
import {rng} from './util';

const N = 280;

/** A small laterally-compressed fish, nose at +z, length 1 (scaled per instance). */
function fishGeometry() {
  const pos: number[] = [];
  const idx: number[] = [];
  const RINGS = 12;
  const SEG = 10;
  for (let k = 0; k <= RINGS; k++) {
    const t = k / RINGS; // 0 nose → 1 peduncle
    const z = 0.5 - t * 0.82;
    const h = 0.1 * Math.pow(Math.sin(Math.PI * Math.min(1, Math.pow(t, 0.62) * 0.92 + 0.04)), 0.9) * (1 - 0.55 * t * t);
    const w = h * 0.42;
    for (let s = 0; s < SEG; s++) {
      const a = (s / SEG) * Math.PI * 2;
      pos.push(Math.cos(a) * w, Math.sin(a) * h + 0.006 * (1 - t), z);
    }
  }
  for (let k = 0; k < RINGS; k++)
    for (let s = 0; s < SEG; s++) {
      const a = k * SEG + s;
      const b = k * SEG + ((s + 1) % SEG);
      const c = (k + 1) * SEG + s;
      const d = (k + 1) * SEG + ((s + 1) % SEG);
      idx.push(a, c, b, b, c, d);
    }
  // forked tail (double-sided triangles in the x = 0 plane)
  const base = pos.length / 3;
  const zp = 0.5 - 0.82;
  pos.push(0, 0.012, zp, 0, 0.13, zp - 0.2, 0, 0.0, zp - 0.12, 0, -0.13, zp - 0.2, 0, -0.012, zp);
  idx.push(base, base + 1, base + 2, base + 2, base + 3, base + 4, base, base + 2, base + 4);
  // dorsal fin
  const df = pos.length / 3;
  pos.push(0, 0.09, 0.12, 0, 0.16, -0.02, 0, 0.085, -0.08);
  idx.push(df, df + 1, df + 2);
  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  g.setIndex(idx);
  g.computeVertexNormals();
  return g;
}

export class School {
  readonly mesh: THREE.InstancedMesh;
  private pos = new Float32Array(N * 3);
  private vel = new Float32Array(N * 3);
  private size = new Float32Array(N);
  private m = new THREE.Matrix4();
  private q = new THREE.Quaternion();
  private s = new THREE.Vector3();
  private f = new THREE.Vector3();
  private o = new THREE.Vector3();
  private up = new THREE.Vector3(0, 1, 0);
  private zero = new THREE.Vector3();
  private target = new THREE.Vector3();
  private seeded = false;
  private clock = 0;
  active = 0;

  constructor() {
    const mat = patchWorld(
      new THREE.MeshStandardMaterial({color: 0xffffff, metalness: 0.7, roughness: 0.3, side: THREE.DoubleSide, envMapIntensity: 1.4}),
      'fish',
      {
        vertexHead: `attribute float aPhase; varying float vLy; varying float vLz;`,
        vertexBody: `
          float bend = pow(clamp(0.5 - position.z, 0.0, 1.4), 1.7);
          transformed.x += sin(uTime * 13.0 + aPhase * 6.2831 - position.z * 7.0) * 0.07 * bend;
          vLy = position.y;
          vLz = position.z;`,
        fragHead: `varying float vLy; varying float vLz; uniform vec3 uBelly; uniform vec3 uBack;`,
        fragColor: `diffuseColor.rgb = mix(vec3(${col3(PAL.fishBelly)}), vec3(${col3(PAL.fishBack)}), smoothstep(-0.01, 0.06, vLy));
          diffuseColor.rgb *= 0.85 + 0.15 * smoothstep(-0.3, 0.4, vLz);`,
      },
    );
    this.mesh = new THREE.InstancedMesh(fishGeometry(), mat, N);
    this.mesh.instanceMatrix.setUsage(THREE.DynamicDrawUsage);
    const r = rng(7);
    const phase = new Float32Array(N);
    for (let i = 0; i < N; i++) {
      phase[i] = r();
      this.size[i] = 0.075 + r() * 0.035;
    }
    this.mesh.geometry.setAttribute('aPhase', new THREE.InstancedBufferAttribute(phase, 1));
    this.mesh.frustumCulled = false;
    this.mesh.visible = false;
  }

  private seed(c: THREE.Vector3) {
    const r = rng(11);
    for (let i = 0; i < N; i++) {
      this.pos[i * 3] = c.x + (r() - 0.5) * 1.6;
      this.pos[i * 3 + 1] = c.y + (r() - 0.5) * 0.6;
      this.pos[i * 3 + 2] = c.z + (r() - 0.5) * 1.2;
      this.vel[i * 3] = -0.6 + (r() - 0.5) * 0.1;
      this.vel[i * 3 + 1] = 0;
      this.vel[i * 3 + 2] = (r() - 0.5) * 0.2;
    }
    this.seeded = true;
  }

  /**
   * active: 0 hidden … 1 swimming. orb: world centre of the orb (kept clear). ray: cursor ray (fish flee it).
   */
  update(dt: number, active: number, orb: THREE.Vector3, rayO: THREE.Vector3 | null, rayD: THREE.Vector3 | null) {
    this.active = active;
    const was = this.mesh.visible;
    this.mesh.visible = active > 0.001;
    if (!this.mesh.visible) return;
    if (!was) this.seeded = false; // reappearing: start the school at its goal, not where it was left
    dt = Math.min(dt, 1 / 30);
    this.clock += dt;
    const w = this.clock * 0.22;
    // the school's goal circles to the right of the orb, so it travels across the frame
    this.target.set(orb.x + 1.9 + Math.cos(w) * 1.5, orb.y - 0.15 + Math.sin(w * 1.3) * 0.35, orb.z - 0.9 + Math.sin(w) * 1.1);
    if (!this.seeded) this.seed(this.target);
    const P = this.pos;
    const Vv = this.vel;
    const R_SEP = 0.11;
    const R_NB = 0.34;
    for (let i = 0; i < N; i++) {
      const ix = i * 3;
      const px = P[ix];
      const py = P[ix + 1];
      const pz = P[ix + 2];
      let sx = 0;
      let sy = 0;
      let sz = 0;
      let ax = 0;
      let ay = 0;
      let az = 0;
      let cx = 0;
      let cy = 0;
      let cz = 0;
      let n = 0;
      for (let j = 0; j < N; j++) {
        if (j === i) continue;
        const jx = j * 3;
        const dx = P[jx] - px;
        const dy = P[jx + 1] - py;
        const dz = P[jx + 2] - pz;
        const d2 = dx * dx + dy * dy + dz * dz;
        if (d2 > R_NB * R_NB) continue;
        n++;
        ax += Vv[jx];
        ay += Vv[jx + 1];
        az += Vv[jx + 2];
        cx += dx;
        cy += dy;
        cz += dz;
        if (d2 < R_SEP * R_SEP) {
          const k = 1 / Math.max(d2, 1e-4);
          sx -= dx * k * 0.02;
          sy -= dy * k * 0.02;
          sz -= dz * k * 0.02;
        }
      }
      let fx = sx * 1.6;
      let fy = sy * 1.6;
      let fz = sz * 1.6;
      if (n > 0) {
        fx += (ax / n - Vv[ix]) * 1.1 + (cx / n) * 0.9;
        fy += (ay / n - Vv[ix + 1]) * 1.1 + (cy / n) * 0.9;
        fz += (az / n - Vv[ix + 2]) * 1.1 + (cz / n) * 0.9;
      }
      // seek the moving goal
      fx += (this.target.x - px) * 0.55;
      fy += (this.target.y - py) * 0.7;
      fz += (this.target.z - pz) * 0.55;
      // keep clear of the orb and the surface
      const ox = px - orb.x;
      const oy = py - orb.y;
      const oz = pz - orb.z;
      const od = Math.hypot(ox, oy, oz);
      if (od < 0.95) {
        const k = ((0.95 - od) / 0.95) * 9 / Math.max(od, 0.05);
        fx += ox * k;
        fy += oy * k;
        fz += oz * k;
      }
      if (py > -0.4) fy -= (py + 0.4) * 8;
      // flee the cursor ray
      if (rayO && rayD) {
        const qx = px - rayO.x;
        const qy = py - rayO.y;
        const qz = pz - rayO.z;
        const t = qx * rayD.x + qy * rayD.y + qz * rayD.z;
        if (t > 0) {
          const ex = qx - rayD.x * t;
          const ey = qy - rayD.y * t;
          const ez = qz - rayD.z * t;
          const e = Math.hypot(ex, ey, ez);
          if (e < 0.7) {
            const k = ((0.7 - e) / 0.7) * 14 / Math.max(e, 0.05);
            fx += ex * k;
            fy += ey * k;
            fz += ez * k;
          }
        }
      }
      let vx = Vv[ix] + fx * dt;
      let vy = Vv[ix + 1] + fy * dt;
      let vz = Vv[ix + 2] + fz * dt;
      const sp = Math.hypot(vx, vy, vz);
      const lim = sp > 1.25 ? 1.25 / sp : sp < 0.42 ? 0.42 / Math.max(sp, 1e-4) : 1;
      vx *= lim;
      vy *= lim * 0.6;
      vz *= lim;
      Vv[ix] = vx;
      Vv[ix + 1] = vy;
      Vv[ix + 2] = vz;
    }
    for (let i = 0; i < N; i++) {
      const ix = i * 3;
      P[ix] += Vv[ix] * dt;
      P[ix + 1] += Vv[ix + 1] * dt;
      P[ix + 2] += Vv[ix + 2] * dt;
      this.f.set(Vv[ix], Vv[ix + 1], Vv[ix + 2]).normalize();
      this.m.lookAt(this.f, this.zero, this.up);
      this.q.setFromRotationMatrix(this.m);
      const sc = this.size[i] * Math.min(1, active * 1.4);
      this.s.set(sc, sc, sc);
      this.o.set(P[ix], P[ix + 1], P[ix + 2]);
      this.m.compose(this.o, this.q, this.s);
      this.mesh.setMatrixAt(i, this.m);
    }
    this.mesh.instanceMatrix.needsUpdate = true;
  }
}

function col3(hex: string) {
  const c = new THREE.Color(hex);
  return `${c.r.toFixed(4)}, ${c.g.toFixed(4)}, ${c.b.toFixed(4)}`;
}
```

## File: `src/engine/shell.ts`

```ts
import * as THREE from 'three';
import {NOISE, ORB_LIGHT, SHARED_PARS, SHELL_OUTLINE, WATER} from './glsl';
import {PAL} from './palette';
import {buildValve, H_LOWER, H_UPPER, SHELL} from './shellGeo';
import {U} from './uniforms';
import {col} from './util';

/** World-space shading helpers shared by the shell and the metal cap. */
export const WORLD_VARYING_VERT = /* glsl */ `
varying vec3 vWorldPos;
`;

/** Patches the sun (directional light 0) so the crystal orb shades anything that uses it. */
export function patchOrbShadow(fragment: string) {
  const chunk = THREE.ShaderChunk.lights_fragment_begin.replace(
    /(vDirectionalShadowCoord\[ i \] \) : 1\.0;\s*#endif)/,
    '$1\n\t\t#if ( UNROLLED_LOOP_INDEX == 0 )\n\t\tdirectLight.color *= orbShade( vWorldPos );\n\t\t#endif',
  );
  if (chunk === THREE.ShaderChunk.lights_fragment_begin) console.warn('[etale] orb shadow patch did not apply');
  return fragment.replace('#include <lights_fragment_begin>', chunk);
}

export function makeShellMaterial() {
  const m = new THREE.MeshPhysicalMaterial({
    color: 0xffffff,
    roughness: 0.45,
    metalness: 0,
    clearcoat: 1,
    clearcoatRoughness: 0.2,
    iridescence: 1,
    iridescenceIOR: 1.38,
    iridescenceThicknessRange: [260, 700],
    sheen: 0.22,
    sheenRoughness: 0.6,
    sheenColor: col('#fff4ea'),
    envMapIntensity: 0.55,
    side: THREE.FrontSide,
  });
  const own = {
    uIvory: {value: col(PAL.ivory)},
    uBand: {value: col(PAL.band)},
    uBlush: {value: col(PAL.blush)},
    uNacre: {value: col(PAL.nacre)},
    uNacreEdge: {value: col(PAL.nacreEdge)},
    uTransCol: {value: col(PAL.translucent)},
    uDetailAmp: {value: 0.0058},
  };
  m.onBeforeCompile = (shader) => {
    Object.assign(shader.uniforms, U, own);
    shader.vertexShader = shader.vertexShader
      .replace(
        '#include <common>',
        `#include <common>
        attribute vec2 aShellUv;
        attribute float aInner;
        varying vec2 vSUv;
        varying float vInner;
        ${WORLD_VARYING_VERT}`,
      )
      .replace(
        '#include <project_vertex>',
        `#include <project_vertex>
        vSUv = aShellUv;
        vInner = aInner;
        vWorldPos = (modelMatrix * vec4(transformed, 1.0)).xyz;`,
      );
    let f = shader.fragmentShader;
    f = f.replace(
      '#include <common>',
      `#include <common>
      varying vec2 vSUv;
      varying float vInner;
      varying vec3 vWorldPos;
      uniform vec3 uIvory; uniform vec3 uBand; uniform vec3 uBlush;
      uniform vec3 uNacre; uniform vec3 uNacreEdge; uniform vec3 uTransCol; uniform float uDetailAmp;
      ${SHARED_PARS}
      ${NOISE}
      ${WATER}
      ${SHELL_OUTLINE}
      ${ORB_LIGHT}
      vec3 shellAlbedo(vec2 suv, float inner) {
        float s = suv.y;
        float th = (suv.x - 0.5) * 3.14159265;
        float rib = ribProfile(th);
        float n1 = vnoise(vec2(th * 6.0, s * 9.0));
        float n2 = vnoise(vec2(th * 26.0, s * 44.0));
        float band = smoothstep(0.55, 0.97, 0.5 + 0.5 * sin((s * 13.0 + n1 * 1.6) * 3.14159));
        vec3 o = uIvory;
        o = mix(o, uBand, band * 0.42 * smoothstep(0.08, 0.5, s));
        float fleck = smoothstep(0.6, 0.92, n2) * rib * smoothstep(0.2, 0.7, s);
        o = mix(o, uBand * 0.9, fleck * 0.32);
        o = mix(o, uBlush, pow(1.0 - s, 3.0) * 0.6);
        // cavity darkening in the rib troughs (dust + occlusion), strongest toward the margin
        o *= mix(1.0, 0.7 + 0.3 * rib, smoothstep(0.1, 0.6, s));
        o *= 0.96 + 0.08 * n2;
        vec3 n = mix(uNacre, uNacreEdge, smoothstep(0.8, 0.99, s));
        n *= 0.965 + 0.05 * vnoise(vec2(th * 4.0, s * 7.0));
        return mix(o, n, inner);
      }
      float shellDetail(vec2 suv, float inner) {
        float s = suv.y;
        float th = (suv.x - 0.5) * 3.14159265;
        float u = (th + SH_B) / (2.0 * SH_B);
        float rl = 0.5 + 0.5 * cos(u * SH_RIBS * 3.0 * 6.2831853);
        float gl = s * 150.0 + vnoise(vec2(th * 8.0, s * 6.0)) * 6.0;
        float aa = 1.0 - smoothstep(0.6, 2.2, fwidth(gl));
        float ridge = pow(abs(sin(gl)), 6.0) * aa;
        float h = (rl * 0.35 * (1.0 - smoothstep(0.8, 2.5, fwidth(u * SH_RIBS * 3.0 * 6.2831853))) + ridge * 0.65) * smoothstep(0.05, 0.4, s);
        float hin = ridge * 0.14 * smoothstep(0.72, 1.0, s);
        return mix(h, hin, inner);
      }
      vec3 perturbN(vec3 p, vec3 n, float h, float faceDir) {
        vec3 dpx = dFdx(p), dpy = dFdy(p);
        float dhx = dFdx(h), dhy = dFdy(h);
        vec3 r1 = cross(dpy, n), r2 = cross(n, dpx);
        float det = dot(dpx, r1) * faceDir;
        vec3 g = sign(det) * (dhx * r1 + dhy * r2);
        return normalize(abs(det) * n - g);
      }`,
    );
    f = f.replace(
      '#include <color_fragment>',
      `#include <color_fragment>
      diffuseColor.rgb = shellAlbedo(vSUv, vInner);
      // wet band at the waterline, and the water's tint on the part that floats below it
      float wet = smoothstep(0.1, 0.0, vWorldPos.y) * step(-0.6, vWorldPos.y);
      diffuseColor.rgb *= mix(1.0, 0.8, wet);
      diffuseColor.rgb *= mix(vec3(1.0), vec3(0.6, 0.79, 0.93), smoothstep(0.0, -0.07, vWorldPos.y));`,
    );
    f = f.replace(
      '#include <roughnessmap_fragment>',
      `#include <roughnessmap_fragment>
      roughnessFactor = mix(0.56, 0.15, vInner);
      roughnessFactor = mix(roughnessFactor, 0.22, smoothstep(0.08, 0.0, vWorldPos.y) * (1.0 - vInner));`,
    );
    f = f.replace(
      '#include <normal_fragment_maps>',
      `#include <normal_fragment_maps>
      normal = perturbN(-vViewPosition, normal, shellDetail(vSUv, vInner) * uDetailAmp, faceDirection);`,
    );
    f = f.replace(
      '#include <lights_physical_fragment>',
      `#include <lights_physical_fragment>
      #ifdef USE_IRIDESCENCE
      material.iridescence = smoothstep(0.35, 1.0, vInner) * 0.9;
      material.iridescenceThickness = mix(260.0, 700.0, 0.7 * vnoise(vSUv * vec2(9.0, 14.0)) + 0.3 * vnoise(vSUv * vec2(31.0, 47.0)));
      #endif
      #ifdef USE_SHEEN
      material.sheenColor *= 1.0 - vInner;
      #endif
      #ifdef USE_CLEARCOAT
      material.clearcoat = mix(0.08, 1.0, vInner);
      material.clearcoatRoughness = mix(0.45, 0.07, vInner);
      #endif`,
    );
    f = f.replace(
      '#include <emissivemap_fragment>',
      `#include <emissivemap_fragment>
      {
        vec3 Vw = normalize(cameraPosition - vWorldPos);
        vec3 Nw = inverseTransformDirection(normal, viewMatrix);
        float thin = mix(0.3, 1.0, smoothstep(0.45, 1.0, vSUv.y));
        float back = pow(max(dot(Vw, -uSunW), 0.0), 3.0) * 0.75 + max(dot(-Nw, uSunW), 0.0) * 0.35;
        float below = smoothstep(0.05, -0.25, cameraPosition.y);
        totalEmissiveRadiance += uTransCol * uSunCol * back * thin * mix(0.1, 0.32, below) * orbShade(vWorldPos);
        totalEmissiveRadiance += orbCaustic(vWorldPos) * uSunCol * max(dot(Nw, uSunW), 0.0) * 0.3;
        // sunlight focused by the surface dances over whatever floats below the waterline
        float sub = smoothstep(0.0, -0.05, vWorldPos.y);
        if (sub > 0.0) totalEmissiveRadiance += diffuseColor.rgb * uSunCol * (causticAt(vWorldPos) - 0.7) * 0.22 * sub * max(dot(Nw, uLightW) * 0.5 + 0.5, 0.0);
      }`,
    );
    f = patchOrbShadow(f);
    f = f.replace(
      '#include <opaque_fragment>',
      `outgoingLight = waterVolume(outgoingLight, vWorldPos);
      #include <opaque_fragment>`,
    );
    shader.fragmentShader = f;
  };
  m.customProgramCacheKey = () => 'etale-shell-v1';
  return m;
}

export class Shell {
  /** floats at the shell centre: bob / roll live here */
  readonly float = new THREE.Group();
  /** the hinge line; both valves hang off it */
  readonly hinge = new THREE.Group();
  readonly upperPivot = new THREE.Group();
  readonly upper: THREE.Mesh;
  readonly lower: THREE.Mesh;
  readonly material: THREE.MeshPhysicalMaterial;

  constructor() {
    const upperGeo = buildValve({H: H_UPPER, outward: 1, ribSign: 1});
    const lowerGeo = buildValve({H: H_LOWER, outward: -1, ribSign: -1});
    for (const g of [upperGeo, lowerGeo]) g.setAttribute('aShellUv', g.getAttribute('uv'));
    this.material = makeShellMaterial();
    this.upper = new THREE.Mesh(upperGeo, this.material);
    this.lower = new THREE.Mesh(lowerGeo, this.material);
    for (const m of [this.upper, this.lower]) {
      m.castShadow = true;
      m.receiveShadow = true;
    }
    this.float.position.set(0, SHELL.ys, 0);
    this.hinge.position.set(0, 0, SHELL.hingeZ);
    this.upperPivot.add(this.upper);
    this.hinge.add(this.lower, this.upperPivot);
    this.float.add(this.hinge);
  }

  /** alpha: valve opening in radians (0 closed, π/2 standing, π flat) */
  update(alpha: number, t: number, calm: number, swellAmp: number) {
    this.upperPivot.rotation.x = -alpha;
    const b = calm * (0.4 + swellAmp);
    this.float.position.y = SHELL.ys + Math.sin(t * 0.8) * 0.012 * b;
    this.float.rotation.x = Math.sin(t * 0.63 + 0.7) * 0.012 * b;
    this.float.rotation.z = Math.sin(t * 0.51) * 0.016 * b;
  }
}
```

## File: `src/engine/shellGeo.ts`

```ts
import * as THREE from 'three';
import {smoothstep} from './util';

/**
 * Parametric scallop valve. Valve-local frame: umbo (beak) at the origin, the hinge line along ±x, the valve
 * growing along +z ("v"), outward = +y. A point is addressed in polar form around the umbo: angle θ from +v
 * toward +x (−π/2 … π/2, the hinge line at both ends) and s = r / R(θ) (0 at the umbo, 1 at the margin).
 *
 * The solid is ONE continuous grid: outer face umbo→margin, a rounded lip, inner face margin→umbo, so normals
 * flow across the lip without a seam. The two hinge-line ends are closed with small flat walls.
 */
export const SHELL = {
  c: 1.45, // distance from umbo to the centre of the body circle
  rho: 1.55, // body circle radius → width 3.1, length 3.0
  earW: 0.74, // half-length of the hinge line (auricles / "ears")
  earV: 0.5, // ear depth along v
  earSlope: 0.62, // the ears' outer edge leans inward as it runs down to the body
  B: 1.3, // half-angle of the ribbed body (≈74°)
  ribs: 17,
  ribAmp: 0.088, // corrugation amplitude at the margin
  hingeZ: -1.45, // world z of the hinge line
  ys: 0.3, // world y of the commissure plane (shell floats with ~0.34 draft)
};
export const H_UPPER = 0.56; // dome height of the upper (lid) valve
export const H_LOWER = 0.64; // dome height of the lower (cup) valve

const smax = (a: number, b: number, k: number) => {
  const h = Math.max(k - Math.abs(a - b), 0) / k;
  return Math.max(a, b) + h * h * k * 0.25;
};

/** 0 in a trough, 1 on a crest; rounded crests, narrow troughs */
export function ribProfile(th: number) {
  const u = (th + SHELL.B) / (2 * SHELL.B);
  if (u <= 0 || u >= 1) return 0;
  const f = 0.5 - 0.5 * Math.cos(u * SHELL.ribs * Math.PI * 2);
  return Math.pow(f, 0.55);
}

/** outline radius from the umbo at angle θ: body circle ∪ ear rectangle, crenulated by the ribs */
export function outlineR(th: number) {
  const {c, rho, earW, earV, earSlope, B} = SHELL;
  const s = Math.sin(th);
  const co = Math.cos(th);
  const body = c * co + Math.sqrt(Math.max(0, rho * rho - c * c * s * s));
  const as = Math.abs(s);
  // ear = trapezoid: hinge line out to earW, outer edge x = earW − earSlope·v, top at v = earV
  const ear = Math.min(earW / Math.max(as + earSlope * co, 1e-4), co > 1e-4 ? earV / co : 1e9);
  const r = smax(body, ear, 0.05);
  const inBody = 1 - smoothstep(B * 0.92, B * 1.02, Math.abs(th));
  return r * (1 + 0.016 * (ribProfile(th) - 0.5) * inBody);
}

export function dome(x: number, v: number, H: number) {
  const dx = x / SHELL.rho;
  const dv = (v - SHELL.c) / (SHELL.rho * 1.02);
  const d2 = dx * dx + dv * dv;
  return d2 < 1 ? H * (1 - d2) : 0;
}

/** ears: flat wings that lift slightly toward the hinge line */
const earY = (v: number) => 0.035 * (1 - smoothstep(0, SHELL.earV * 1.2, v));

export function ribDisp(th: number, s: number) {
  const a = Math.abs(th);
  if (a >= SHELL.B) return 0;
  const env = smoothstep(0.04, 0.8, s) * (0.4 + 0.6 * s);
  const side = 1 - 0.45 * smoothstep(0.75, 1.0, a / SHELL.B);
  return SHELL.ribAmp * env * side * (ribProfile(th) - 0.5) * 2;
}

export const thickness = (s: number) => 0.075 + (0.03 - 0.075) * Math.pow(s, 0.8);

export interface ValveOpts {
  H: number;
  outward: 1 | -1;
  /** −1 shifts the corrugation half a rib so the lower valve's margin interlocks with the upper's */
  ribSign: 1 | -1;
  NT?: number;
  NR?: number;
  K?: number;
}

/** outer and inner surface heights (outward-positive, before mirroring) */
export function surface(th: number, s: number, o: Pick<ValveOpts, 'H' | 'ribSign'>) {
  const R = outlineR(th);
  const r = s * R;
  const x = r * Math.sin(th);
  const v = r * Math.cos(th);
  const d = smax(dome(x, v, o.H), earY(v), 0.04);
  const rib = ribDisp(th, s) * o.ribSign;
  return {x, v, yo: d + rib, yi: d + 0.85 * rib - thickness(s)};
}

export function buildValve(o: ValveOpts): THREE.BufferGeometry {
  const NT = o.NT ?? 264;
  const NR = o.NR ?? 74;
  const K = o.K ?? 6;
  const M = NR + 1 + (K - 1) + NR + 1; // rows: outer, lip interior, inner
  const cols = NT + 1;
  const pos: number[] = [];
  const uv: number[] = [];
  const inner: number[] = [];
  const sOf = (j: number) => 1 - Math.pow(1 - j / NR, 1.35);

  // grid cells: (row r, column i) → [x, y, z, u, s, inner]
  const data = new Float32Array(M * cols * 6);
  const put = (r: number, i: number, x: number, y: number, z: number, s: number, inn: number) => {
    const k = (r * cols + i) * 6;
    data[k] = x;
    data[k + 1] = y * o.outward;
    data[k + 2] = z;
    data[k + 3] = i / NT;
    data[k + 4] = s;
    data[k + 5] = inn;
  };
  for (let i = 0; i <= NT; i++) {
    const th = -Math.PI / 2 + (Math.PI * i) / NT;
    const pts = [];
    for (let j = 0; j <= NR; j++) pts.push(surface(th, sOf(j), o));
    const rx = Math.sin(th);
    const rz = Math.cos(th);
    for (let j = 0; j <= NR; j++) put(j, i, pts[j].x, pts[j].yo, pts[j].v, sOf(j), 0);
    const m = pts[NR];
    const cy = (m.yo + m.yi) / 2;
    const half = (m.yo - m.yi) / 2;
    for (let k = 1; k < K; k++) {
      const ph = (Math.PI * k) / K;
      const bulge = Math.sin(ph) * half * 1.05;
      put(NR + k, i, m.x + rx * bulge, cy + Math.cos(ph) * half, m.v + rz * bulge, 1, k / K);
    }
    for (let j = NR; j >= 0; j--) put(NR + K + (NR - j), i, pts[j].x, pts[j].yi, pts[j].v, sOf(j), 1);
  }
  const cell = (r: number, i: number) => data.subarray((r * cols + i) * 6, (r * cols + i) * 6 + 6);
  for (let r = 0; r < M; r++)
    for (let i = 0; i <= NT; i++) {
      const g = cell(r, i);
      pos.push(g[0], g[1], g[2]);
      uv.push(g[3], g[4]);
      inner.push(g[5]);
    }
  const idx: number[] = [];
  const at = (r: number, i: number) => r * cols + i;
  for (let r = 0; r < M - 1; r++)
    for (let i = 0; i < NT; i++) {
      const a = at(r, i);
      const b = at(r, i + 1);
      const c = at(r + 1, i);
      const d = at(r + 1, i + 1);
      if (o.outward > 0) idx.push(a, c, b, b, c, d);
      else idx.push(a, b, c, b, d, c);
    }

  // hinge-line walls at both ends: separate vertices so they keep their own flat normals (facing −z)
  const wall = (i: number) => {
    const base = pos.length / 3;
    const loop: number[] = [];
    for (let r = 0; r < M; r++) {
      const g = cell(r, i);
      pos.push(g[0], g[1], g[2]);
      uv.push(g[3], g[4]);
      inner.push(0.5);
      loop.push(base + r);
    }
    const P = (n: number) => new THREE.Vector3(pos[n * 3], pos[n * 3 + 1], pos[n * 3 + 2]);
    const tri = (a: number, b: number, c: number) => {
      const n = new THREE.Vector3().subVectors(P(b), P(a)).cross(new THREE.Vector3().subVectors(P(c), P(a)));
      if (n.lengthSq() < 1e-16) return;
      if (n.z > 0) idx.push(a, c, b);
      else idx.push(a, b, c);
    };
    for (let j = 0; j < NR; j++) {
      const oj = loop[j];
      const oj1 = loop[j + 1];
      const ij = loop[M - 1 - j];
      const ij1 = loop[M - 2 - j];
      tri(oj, oj1, ij);
      tri(oj1, ij1, ij);
    }
    // lip fan
    const ca = P(loop[NR]).add(P(loop[NR + K])).multiplyScalar(0.5);
    const cIdx = pos.length / 3;
    pos.push(ca.x, ca.y, ca.z);
    uv.push(i / NT, 1);
    inner.push(0.5);
    for (let k = NR; k < NR + K; k++) tri(cIdx, loop[k], loop[k + 1]);
  };
  wall(0);
  wall(NT);

  const g = new THREE.BufferGeometry();
  g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
  g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2));
  g.setAttribute('aInner', new THREE.Float32BufferAttribute(inner, 1));
  g.setIndex(idx);
  g.computeVertexNormals();
  g.computeBoundingSphere();
  return g;
}

/** height of the lower valve's inner (cup) surface below the commissure plane at the in-plane point (x, v) */
export function lowerCupDepth(x: number, v: number) {
  const r = Math.hypot(x, v);
  const th = Math.atan2(x, Math.max(v, 1e-4));
  const s = Math.min(1, r / outlineR(th));
  const p = surface(th, s, {H: H_LOWER, ribSign: -1});
  return p.yi;
}
```

## File: `src/engine/sky.ts`

```ts
import * as THREE from 'three';
import {NOISE, SHARED_PARS, SKY, WATER} from './glsl';
import {U} from './uniforms';
import {LAYER_MAIN} from './water';

const VERT = /* glsl */ `
varying vec3 vDir;
void main() {
  vDir = position;
  vec4 w = modelMatrix * vec4(position, 1.0);
  gl_Position = projectionMatrix * viewMatrix * w;
  gl_Position.z = gl_Position.w * 0.99999;   // pinned to the far plane
}
`;

const FRAG = /* glsl */ `
varying vec3 vDir;
${SHARED_PARS}
${NOISE}
${SKY}
${WATER}
void main() {
  vec3 d = normalize(vDir);
  vec3 c = skyColor(d);
  c = waterVolume(c, uCamW + d * 600.0);
  gl_FragColor = vec4(c, 1.0);
}
`;

export function createSky() {
  const m = new THREE.Mesh(
    new THREE.SphereGeometry(800, 48, 24),
    new THREE.ShaderMaterial({uniforms: {...U}, vertexShader: VERT, fragmentShader: FRAG, side: THREE.BackSide, depthWrite: false}),
  );
  m.layers.set(LAYER_MAIN);
  m.frustumCulled = false;
  m.renderOrder = -10;
  return m;
}

const ENV_FRAG = /* glsl */ `
varying vec3 vDir;
${SHARED_PARS}
${NOISE}
${SKY}
void main() {
  vec3 d = normalize(vDir);
  vec3 c = d.y >= 0.0 ? skyColor(d) : mix(uScatterShallow * 0.5, uHorizon * 0.45, exp(d.y * 6.0));
  c += studio(d) * 0.55;
  gl_FragColor = vec4(c, 1.0);
}
`;

/** PMREM environment: the dawn sky over a dark sea plus the studio softboxes, for the PBR shell and metal. */
export function buildEnvironment(renderer: THREE.WebGLRenderer) {
  const scene = new THREE.Scene();
  const mesh = new THREE.Mesh(
    new THREE.SphereGeometry(50, 64, 32),
    new THREE.ShaderMaterial({uniforms: {...U}, vertexShader: `varying vec3 vDir; void main() { vDir = position; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }`, fragmentShader: ENV_FRAG, side: THREE.BackSide}),
  );
  scene.add(mesh);
  const pmrem = new THREE.PMREMGenerator(renderer);
  const rt = pmrem.fromScene(scene, 0, 0.1, 100);
  pmrem.dispose();
  mesh.geometry.dispose();
  (mesh.material as THREE.Material).dispose();
  return rt.texture;
}
```

## File: `src/engine/timeline.ts`

```ts
import {DEG, range, smooth, Track} from './util';

/**
 * Scroll choreography, p ∈ [0, 1]. One unbroken camera move in six beats:
 *   0.00–0.10  Hero     overhead, shell closed on caustic water
 *   0.10–0.28  Shell    rings spread, the lid hinges back, the crystal orb is revealed lying in the cup
 *   0.28–0.45  Notes    the orb lifts toward the camera, its shadow and caustic separate on the nacre
 *   0.45–0.64  Surface  the camera swings down to the waterline: horizon, dusk sky, the lid stands up
 *   0.64–0.82  Deep     the orb dives, the camera follows it through the surface (over-under), shafts, fish
 *   0.82–1.00  Shop     the orb hangs in blue behind a glass lens with the product details
 * The orb is turned with the camera's elevation, so on screen it stays face-on while the world swings.
 */
const T = {
  elev: new Track([
    [0, 74],
    [0.43, 74],
    [0.6, 6],
    [0.645, 4.5],
    [0.705, 0.4],
    [0.79, -6.5],
    [0.88, -4],
    [1, -3.5],
  ]),
  dist: new Track([
    [0, 11.6],
    [0.1, 11.6],
    [0.25, 13.2],
    [0.3, 13.2],
    [0.42, 12.9],
    [0.6, 8.6],
    [0.645, 8.3],
    [0.8, 7.4],
    [0.88, 6.9],
    [1, 6.7],
  ]),
  ty: new Track([
    [0, 0.25],
    [0.42, 0.32],
    [0.6, 1.25],
    [0.645, 1.2],
    [0.73, -0.25],
    [0.8, -1.1],
    [1, -1.3],
  ]),
  tz: new Track([
    [0, 0.05],
    [0.1, 0.05],
    [0.25, -1.25],
    [0.3, -1.2],
    [0.42, -1.12],
    [0.6, 0.05],
    [0.645, 0.1],
    [0.8, 0.75],
    [1, 0.8],
  ]),
  fov: new Track([
    [0, 30],
    [0.45, 30],
    [0.6, 32],
    [1, 32],
  ]),
  valve: new Track([
    [0, 0],
    [0.085, 0],
    [0.105, 6],
    [0.235, 154],
    [0.45, 154],
    [0.6, 104],
    [1, 104],
  ]),
  orbY: new Track([
    [0, 0.27],
    [0.29, 0.27],
    [0.4, 1.25],
    [0.45, 1.25],
    [0.6, 1.15],
    [0.645, 1.12],
    [0.7, -0.9],
    [0.76, -1.45],
    [1, -1.55],
  ]),
  orbZ: new Track([
    [0, 0.15],
    [0.45, 0.15],
    [0.6, 0.25],
    [0.645, 0.3],
    [0.76, 1.0],
    [1, 1.05],
  ]),
  sunElev: new Track([
    [0, 52],
    [0.45, 52],
    [0.6, 13],
    [1, 13],
  ]),
  floor: new Track([
    [0, 3.2],
    [0.47, 3.2],
    [0.58, 16],
    [1, 16],
  ]),
  waves: new Track([
    [0, 0.3],
    [0.47, 0.3],
    [0.6, 1],
    [1, 1],
  ]),
  dusk: new Track([
    [0, 0],
    [0.47, 0],
    [0.6, 1],
    [1, 1],
  ]),
  // horizontal lens shift (fraction of the width): the subject sits right of the copy, then left of the shop card
  shiftX: new Track([
    [0, -0.075],
    [0.43, -0.075],
    [0.58, -0.03],
    [0.64, 0],
    [0.84, 0],
    [0.92, 0.185],
    [1, 0.185],
  ]),
  // the view path through water is clearer in the deep chapters, so the flacon stays crisp
  clarity: new Track([
    [0, 1],
    [0.62, 1],
    [0.73, 0.42],
    [0.84, 0.42],
    [0.92, 0.3],
    [1, 0.3],
  ]),
  copyShade: new Track([
    [0, 1],
    [0.84, 1],
    [0.9, 0],
    [1, 0],
  ]),
};

export interface Frame {
  elev: number; // radians, camera elevation above the target (90° = straight down)
  dist: number;
  ty: number;
  tz: number;
  fov: number;
  valve: number; // radians
  orbY: number;
  orbZ: number;
  sunElev: number; // radians
  floor: number;
  waves: number;
  dusk: number;
  shiftX: number; // horizontal lens shift (fraction of width) for the shop composition
  lens: number; // 0..1 glass slab
  fish: number; // 0..1 school present
  clarity: number;
  copyShade: number;
  rise: number; // 0 lying in the cup → 1 lifted and turned to face the camera
}

export function makeFrame(): Frame {
  return {elev: 0, dist: 0, ty: 0, tz: 0, fov: 30, valve: 0, orbY: 0, orbZ: 0, sunElev: 0, floor: 0, waves: 0, dusk: 0, shiftX: 0, lens: 0, fish: 0, clarity: 1, copyShade: 1, rise: 0};
}

export function sample(p: number, f: Frame): Frame {
  f.elev = T.elev.at(p) * DEG;
  f.dist = T.dist.at(p);
  f.ty = T.ty.at(p);
  f.tz = T.tz.at(p);
  f.fov = T.fov.at(p);
  f.valve = T.valve.at(p) * DEG;
  f.orbY = T.orbY.at(p);
  f.orbZ = T.orbZ.at(p);
  f.sunElev = T.sunElev.at(p) * DEG;
  f.floor = T.floor.at(p);
  f.waves = T.waves.at(p);
  f.dusk = T.dusk.at(p);
  f.shiftX = T.shiftX.at(p);
  f.lens = smooth(range(p, 0.84, 0.925));
  f.fish = smooth(range(p, 0.69, 0.76));
  f.clarity = T.clarity.at(p);
  f.copyShade = T.copyShade.at(p);
  f.rise = smooth(range(p, 0.29, 0.4));
  return f;
}

/** scroll positions where one-shot events fire (forward scrolling) */
export const EVENTS = {
  open: 0.11,
  rise: 0.3,
  tilt: 0.47,
};
```

## File: `src/engine/uniforms.ts`

```ts
import * as THREE from 'three';
import {PAL, WATER_SIGMA} from './palette';
import {col} from './util';

/**
 * One set of uniform objects shared by reference across every scene material (see SHARED_PARS in glsl.ts).
 * The engine writes `.value` once per frame and every shader sees it.
 */
export const U = {
  uTime: {value: 0},
  uCamW: {value: new THREE.Vector3()},
  uPortT: {value: 1.6},
  uFogMode: {value: 0},
  uSigma: {value: new THREE.Vector3(...WATER_SIGMA)},
  uScatterShallow: {value: col(PAL.scatterShallow)},
  uScatterDeep: {value: col(PAL.scatterDeep)},
  uSunW: {value: new THREE.Vector3(0, 1, 0)},
  uLightW: {value: new THREE.Vector3(0, 1, 0)},
  uSunCol: {value: col(PAL.sun).multiplyScalar(3)},
  uZenith: {value: col(PAL.zenithDay)},
  uSky: {value: col(PAL.skyDay)},
  uHorizon: {value: col(PAL.horizonDay)},
  uSunGlow: {value: col(PAL.sunGlowDay)},
  uWaveAmp: {value: 0.35},
  uRipple: {value: null as THREE.Texture | null},
  uRippleRegion: {value: new THREE.Vector4(-9, -9, 18, 1 / 512)},
  uRippleAmp: {value: 1},
  uOrb: {value: new THREE.Vector4(0, 0, 0, 0.5)},
  uLiquidTint: {value: col(PAL.liquidTint)},
  uHingeW: {value: new THREE.Vector3()},
  uValveAng: {value: 0},
  uUnderLight: {value: 1},
  uCaustic: {value: null as THREE.Texture | null},
  uCausticRegion: {value: new THREE.Vector4(-9, -9, 18, 0)},
  uClarity: {value: 1},
  /** 0 … 1: how much the flacon (glass, liquid, gold) is lit as a product instead of tinted by the sea */
  uProduct: {value: 0},
};

export type SharedUniforms = typeof U;
```

## File: `src/engine/util.ts`

```ts
import * as THREE from 'three';

export const clamp01 = (x: number) => (x < 0 ? 0 : x > 1 ? 1 : x);
export const clamp = (x: number, a: number, b: number) => (x < a ? a : x > b ? b : x);
export const range = (x: number, a: number, b: number) => clamp01((x - a) / (b - a));
export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
export const smooth = (t: number) => t * t * (3 - 2 * t);
export const smoother = (t: number) => t * t * t * (t * (t * 6 - 15) + 10);
export const ease = (t: number) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);
export const easeOut = (t: number) => 1 - Math.pow(1 - t, 3);
export const damp = (cur: number, to: number, k: number, dt: number) => lerp(cur, to, 1 - Math.exp(-k * dt));
export const smoothstep = (a: number, b: number, x: number) => smooth(clamp01((x - a) / (b - a)));
export const DEG = Math.PI / 180;

export function rng(seed: number) {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

/** sRGB hex → linear working-space colour */
export const col = (hex: string) => new THREE.Color(hex);

/**
 * Monotone cubic (Fritsch–Carlson) keyframe track: passes through every key, never overshoots, and holds flat
 * wherever two neighbouring keys share a value. End tangents are zero so the motion eases in and out of the ends.
 */
export class Track {
  private xs: number[];
  private ys: number[];
  private ms: number[];
  constructor(keys: [number, number][]) {
    const k = [...keys].sort((a, b) => a[0] - b[0]);
    this.xs = k.map((q) => q[0]);
    this.ys = k.map((q) => q[1]);
    const n = k.length;
    const d: number[] = [];
    for (let i = 0; i < n - 1; i++) d.push((this.ys[i + 1] - this.ys[i]) / Math.max(1e-9, this.xs[i + 1] - this.xs[i]));
    const m = new Array(n).fill(0);
    for (let i = 1; i < n - 1; i++) m[i] = d[i - 1] * d[i] <= 0 ? 0 : (d[i - 1] + d[i]) / 2;
    for (let i = 0; i < n - 1; i++) {
      if (d[i] === 0) {
        m[i] = 0;
        m[i + 1] = 0;
        continue;
      }
      const a = m[i] / d[i];
      const b = m[i + 1] / d[i];
      const s = a * a + b * b;
      if (s > 9) {
        const t = 3 / Math.sqrt(s);
        m[i] = t * a * d[i];
        m[i + 1] = t * b * d[i];
      }
    }
    this.ms = m;
  }
  at(x: number) {
    const {xs, ys, ms} = this;
    const n = xs.length;
    if (x <= xs[0]) return ys[0];
    if (x >= xs[n - 1]) return ys[n - 1];
    let i = 0;
    while (i < n - 2 && x > xs[i + 1]) i++;
    const h = xs[i + 1] - xs[i];
    const t = (x - xs[i]) / h;
    const t2 = t * t;
    const t3 = t2 * t;
    return (2 * t3 - 3 * t2 + 1) * ys[i] + (t3 - 2 * t2 + t) * h * ms[i] + (-2 * t3 + 3 * t2) * ys[i + 1] + (t3 - t2) * h * ms[i + 1];
  }
}
```

## File: `src/engine/water.ts`

```ts
import * as THREE from 'three';
import {NOISE, RIPPLE, SHARED_PARS, SKY, SWELL, WATER} from './glsl';
import {U} from './uniforms';

export const LAYER_MAIN = 1;

const VERT = /* glsl */ `
varying vec3 vWorld;
void main() {
  vec4 w = modelMatrix * vec4(position, 1.0);
  vWorld = w.xyz;
  gl_Position = projectionMatrix * viewMatrix * w;
}
`;

const FRAG = /* glsl */ `
uniform sampler2D uMirTop;
uniform sampler2D uMirBot;
uniform mat4 uMirTopMat;
uniform mat4 uMirBotMat;
uniform float uMirTopOn;
uniform float uMirBotOn;
uniform vec4 uHullE;      // waterline ellipse of the floating hull: cx, cz, rx, rz
varying vec3 vWorld;
${SHARED_PARS}
${NOISE}
${SKY}
${WATER}
${SWELL}
${RIPPLE}

vec3 surfaceNormal(vec2 xz, float dist) {
  vec3 s = swell(xz);
  vec3 r = ripple(xz);
  float fd = 1.0 - smoothstep(5.0, 45.0, dist);
  vec3 n1 = gnoise2d(xz * 3.1 + vec2(uTime * 0.21, -uTime * 0.17));
  vec3 n2 = gnoise2d(xz * 6.9 + vec2(-uTime * 0.33, uTime * 0.29));
  vec2 g = s.yz + r.yz + (n1.yz * 3.1 * 0.0042 + n2.yz * 6.9 * 0.0017) * fd * (0.35 + uWaveAmp);
  return normalize(vec3(-g.x, 1.0, -g.y));
}

void main() {
  vec3 wp = vWorld;
  vec3 toC = uCamW - wp;
  float dist = length(toC);
  if (dist < uPortT) discard;          // inside the dome port
  vec3 V = toC / dist;
  vec3 dir = -V;
  vec3 N = surfaceNormal(wp.xz, dist);
  vec2 hq = (wp.xz - uHullE.xy) / uHullE.zw;
  float he = (length(hq) - 1.0) * min(uHullE.z, uHullE.w);

  if (dir.y < 0.0) {
    // ---- from above: reflection layer over the (separately fogged) water body
    float cosT = clamp(dot(N, V), 0.0, 1.0);
    float F = 0.028 + 0.972 * pow(1.0 - cosT, 5.0);
    vec3 R = reflect(dir, N);
    R.y = abs(R.y);
    vec3 refl = skyColor(R);
    if (uMirTopOn > 0.5) {
      vec4 mc = uMirTopMat * vec4(wp.x + N.x * 0.4, 0.0, wp.z + N.z * 0.4, 1.0);
      vec4 m = texture2D(uMirTop, mc.xy / mc.w);
      refl = mix(refl, m.rgb, m.a);
    }
    float sd = max(dot(R, uSunW), 0.0);
    vec3 spec = uSunCol * (pow(sd, 1100.0) * 42.0 + pow(sd, 120.0) * 0.7);
    vec3 c = refl * F + spec;
    float a = F;
    // where the hull sits in the water: a soft contact shade on the water, then a bright meniscus line
    float contact = exp(-max(he, 0.0) * 4.5) * smoothstep(-0.06, 0.02, he);
    a = max(a, contact * 0.42);
    float men = exp(-max(he, 0.0) * 34.0) * smoothstep(-0.04, 0.0, he);
    c += (uSunCol * 0.05 + refl * 0.3) * men;
    a = max(a, men * 0.35);
    // far field melts into the horizon haze
    float far = smoothstep(140.0, 900.0, dist);
    c = mix(c, skyColor(normalize(vec3(dir.x, 0.01, dir.z))) * 0.97, far);
    a = mix(a, 1.0, far);
    gl_FragColor = vec4(c, a);
  } else {
    // ---- from below: Snell's window inside, total internal reflection outside
    vec3 Nd = -N;
    vec3 T = refract(dir, Nd, 1.333);
    vec3 R = reflect(dir, Nd);
    vec3 under = inScatter(wp, R) * 1.1 + uScatterShallow * 0.18 * uUnderLight;
    // the underside catches the sunlight it lets through: a slow caustic shimmer across the ceiling of the sea
    vec2 cuv = (wp.xz - uCausticRegion.xy) / uCausticRegion.z;
    vec2 ce = smoothstep(vec2(0.0), vec2(0.1), cuv) * smoothstep(vec2(0.0), vec2(0.1), 1.0 - cuv);
    float cs = mix(0.75 + 0.5 * vnoise(wp.xz * 1.3 + uTime * 0.12), textureLod(uCaustic, clamp(cuv, 0.0, 1.0), 1.0).r, ce.x * ce.y);
    under += uSunCol * uScatterShallow * 0.2 * cs * cs * uUnderLight;
    if (uMirBotOn > 0.5) {
      vec4 mc = uMirBotMat * vec4(wp.x + N.x * 0.4, 0.0, wp.z + N.z * 0.4, 1.0);
      vec4 m = texture2D(uMirBot, mc.xy / mc.w);
      under = mix(under, m.rgb, m.a);
    }
    vec3 c;
    if (dot(T, T) < 1e-6) {
      c = under;
    } else {
      float cosT = clamp(T.y, 0.0, 1.0);
      float F = 0.02 + 0.98 * pow(1.0 - cosT, 5.0);
      vec3 sky = skyColor(T) + uSunCol * pow(max(dot(T, uSunW), 0.0), 500.0) * 16.0;
      c = mix(sky, under, F);
      c += uSunCol * 0.05 * pow(1.0 - cosT, 8.0);   // bright rim of Snell's window
    }
    c = waterVolume(c, wp);
    gl_FragColor = vec4(c, 1.0);
  }
}
`;

/** One reflection target + its virtual camera. */
class Mirror {
  readonly rt: THREE.WebGLRenderTarget;
  readonly cam = new THREE.PerspectiveCamera();
  readonly matrix = new THREE.Matrix4();
  private bias = new THREE.Matrix4().set(0.5, 0, 0, 0.5, 0, 0.5, 0, 0.5, 0, 0, 0.5, 0.5, 0, 0, 0, 1);
  private v = new THREE.Vector3();
  private f = new THREE.Vector3();
  private up = new THREE.Vector3();

  constructor() {
    this.rt = new THREE.WebGLRenderTarget(2, 2, {type: THREE.HalfFloatType, depthBuffer: true});
    this.rt.texture.generateMipmaps = false;
  }

  /** mirror `camera` across the plane y = 0 */
  aim(camera: THREE.PerspectiveCamera) {
    camera.getWorldPosition(this.v);
    camera.getWorldDirection(this.f);
    this.up.set(0, 1, 0).applyQuaternion(camera.quaternion);
    this.v.y = -this.v.y;
    this.f.y = -this.f.y;
    this.up.y = -this.up.y;
    this.cam.position.copy(this.v);
    this.cam.up.copy(this.up);
    this.cam.lookAt(this.v.clone().add(this.f));
    this.cam.fov = Math.min(150, camera.fov * 1.18);
    this.cam.aspect = camera.aspect;
    this.cam.near = camera.near;
    this.cam.far = camera.far;
    this.cam.updateProjectionMatrix();
    this.cam.updateMatrixWorld();
    this.matrix.copy(this.bias).multiply(this.cam.projectionMatrix).multiply(this.cam.matrixWorldInverse);
  }
}

export class Water {
  readonly mesh: THREE.Mesh;
  readonly uniforms: Record<string, THREE.IUniform>;
  readonly top = new Mirror();
  readonly bottom = new Mirror();
  private clipTop = [new THREE.Plane(new THREE.Vector3(0, 1, 0), 0.0)];
  private clipBottom = [new THREE.Plane(new THREE.Vector3(0, -1, 0), 0.0)];

  constructor() {
    this.uniforms = {
      ...U,
      uMirTop: {value: this.top.rt.texture},
      uMirBot: {value: this.bottom.rt.texture},
      uMirTopMat: {value: this.top.matrix},
      uMirBotMat: {value: this.bottom.matrix},
      uMirTopOn: {value: 0},
      uMirBotOn: {value: 0},
      uHullE: {value: new THREE.Vector4(0, 0, 1.13, 1.15)},
    };
    const mat = new THREE.ShaderMaterial({
      uniforms: this.uniforms,
      vertexShader: VERT,
      fragmentShader: FRAG,
      transparent: true,
      depthWrite: false,
      side: THREE.DoubleSide,
      blending: THREE.CustomBlending,
      blendSrc: THREE.OneFactor,
      blendDst: THREE.OneMinusSrcAlphaFactor,
      blendSrcAlpha: THREE.OneFactor,
      blendDstAlpha: THREE.OneMinusSrcAlphaFactor,
    });
    const g = new THREE.PlaneGeometry(3000, 3000, 1, 1);
    g.rotateX(-Math.PI / 2);
    this.mesh = new THREE.Mesh(g, mat);
    this.mesh.layers.set(LAYER_MAIN);
    this.mesh.frustumCulled = false;
    this.mesh.renderOrder = 10;
  }

  setSize(w: number, h: number) {
    const mw = Math.max(2, Math.round(w * 0.5));
    const mh = Math.max(2, Math.round(h * 0.5));
    this.top.rt.setSize(mw, mh);
    this.bottom.rt.setSize(mw, mh);
  }

  /**
   * Reflection passes. Above the surface the mirror shows what floats above it (clip y ≥ 0, no fog);
   * below, total internal reflection shows the underwater world (clip y ≤ 0, fully fogged path).
   */
  renderMirrors(renderer: THREE.WebGLRenderer, scene: THREE.Scene, camera: THREE.PerspectiveCamera, needTop: boolean, needBottom: boolean, layerMask: number) {
    const prevTarget = renderer.getRenderTarget();
    const prevClip = renderer.clippingPlanes;
    const prevClear = renderer.getClearColor(new THREE.Color());
    const prevAlpha = renderer.getClearAlpha();
    const camW = U.uCamW.value.clone();
    renderer.setClearColor(0x000000, 0);
    const pass = (m: Mirror, clip: THREE.Plane[], fog: number) => {
      m.aim(camera);
      m.cam.layers.mask = layerMask;
      U.uFogMode.value = fog;
      U.uCamW.value.copy(m.cam.position);
      renderer.clippingPlanes = clip;
      renderer.setRenderTarget(m.rt);
      renderer.clear(true, true, false);
      renderer.render(scene, m.cam);
    };
    if (needTop) pass(this.top, this.clipTop, 1);
    if (needBottom) pass(this.bottom, this.clipBottom, 2);
    this.uniforms.uMirTopOn.value = needTop ? 1 : 0;
    this.uniforms.uMirBotOn.value = needBottom ? 1 : 0;
    U.uFogMode.value = 0;
    U.uCamW.value.copy(camW);
    renderer.clippingPlanes = prevClip;
    renderer.setRenderTarget(prevTarget);
    renderer.setClearColor(prevClear, prevAlpha);
  }
}
```

## File: `src/ui/Chrome.tsx`

```tsx
import {forwardRef, useEffect, useRef, useState} from 'react';
import {BRAND, CHAPTERS, NAV} from '../content';

/** The house mark: a scallop drawn as a fan of ribs from the hinge, with a pearl. */
export function ScallopMark({size = 20, className = ''}: {size?: number; className?: string}) {
  const ribs = [-58, -39, -19.5, 0, 19.5, 39, 58];
  return (
    <svg width={size} height={size} viewBox="-12 -12 24 24" className={className} aria-hidden>
      <g fill="none" stroke="currentColor" strokeWidth="0.85" strokeLinecap="round">
        <path d="M-8.6 -6.2 L-4.2 -8.6 L0 -9.2 L4.2 -8.6 L8.6 -6.2" />
        <path d="M-8.6 -6.2 C-12 1 -7 9.6 0 10.2 C7 9.6 12 1 8.6 -6.2" />
        {ribs.map((a) => {
          const r = (a * Math.PI) / 180;
          return <line key={a} x1={0} y1={-8.9} x2={Math.sin(r) * 9.6} y2={-8.9 + Math.cos(r) * 18.4} />;
        })}
      </g>
    </svg>
  );
}

export function Nav({bag, bump, sound, onSound, onJump}: {bag: number; bump: number; sound: boolean; onSound: () => void; onJump: (p: number) => void}) {
  const [open, setOpen] = useState(false);
  return (
    <header className="pointer-events-none fixed inset-x-0 top-0 z-30 flex items-start justify-between px-5 pt-5 md:px-[4.2vw] md:pt-8">
      <a
        href="#"
        data-hot
        onClick={(e) => {
          e.preventDefault();
          onJump(0);
        }}
        className="pointer-events-auto flex items-center gap-3"
        aria-label={`${BRAND}, back to the top`}
      >
        <ScallopMark size={22} className="text-pearl drop-shadow-[0_1px_8px_rgba(3,10,32,0.45)]" />
        <span className="display halo pl-[0.32em] text-[19px] tracking-[0.32em] text-pearl">{BRAND}</span>
      </a>

      <nav className="pointer-events-auto hidden items-center gap-10 md:flex" aria-label="Sections">
        {NAV.map((l) => (
          <button key={l.label} data-hot onClick={() => onJump(l.p)} className="ulink halo cursor-pointer font-mono text-label uppercase text-pearl/90">
            {l.label}
          </button>
        ))}
        <span className="h-3 w-px bg-pearl/30" />
        <button data-hot onClick={onSound} className="halo flex cursor-pointer items-center gap-2.5 font-mono text-label uppercase text-pearl/90" aria-pressed={sound} aria-label={sound ? 'Sound off' : 'Sound on'}>
          <span className={`eq flex h-3 items-end gap-[2px] ${sound ? 'on' : ''}`}>
            {[0.45, 0.9, 0.6, 1].map((h, i) => (
              <span key={i} className="block w-px bg-pearl/90" style={{height: `${sound ? 12 : h * 6}px`}} />
            ))}
          </span>
          Sound
        </button>
        <button data-hot onClick={() => onJump(1)} className="halo flex cursor-pointer items-center gap-2 font-mono text-label uppercase text-pearl">
          Bag
          <span key={bump} className={`inline-flex h-[18px] min-w-[18px] items-center justify-center rounded-full border border-pearl/70 px-1 text-[10px] tracking-normal ${bump ? 'bump' : ''}`}>
            {bag}
          </span>
        </button>
      </nav>

      <button className="pointer-events-auto halo cursor-pointer font-mono text-label uppercase md:hidden" onClick={() => setOpen((o) => !o)} aria-expanded={open}>
        {open ? 'Close' : `Menu · ${bag}`}
      </button>
      {open && (
        <div className="pointer-events-auto fixed inset-x-5 top-16 flex flex-col gap-5 md:hidden">
          {[...NAV, {label: 'The flacon', p: 1}].map((l) => (
            <button
              key={l.label}
              onClick={() => {
                setOpen(false);
                onJump(l.p);
              }}
              className="display halo cursor-pointer text-left text-[30px]"
            >
              {l.label}
            </button>
          ))}
        </div>
      )}
    </header>
  );
}

export function Rail({active, onJump}: {active: number; onJump: (p: number) => void}) {
  return (
    <aside className={`pointer-events-none fixed right-[2.6vw] top-1/2 z-20 hidden -translate-y-1/2 transition-opacity duration-700 md:block ${active === CHAPTERS.length - 1 ? 'opacity-0' : 'opacity-100'}`} aria-label="Chapters">
      <ol className="flex flex-col items-end gap-[15px]">
        {CHAPTERS.map((c, i) => (
          <li key={c.id}>
            <button data-hot onClick={() => onJump(c.anchor)} className="pointer-events-auto group flex cursor-pointer items-center gap-3 py-1" aria-label={c.rail} aria-current={i === active}>
              <span
                className={`halo whitespace-nowrap font-mono text-label uppercase transition-all duration-500 ${
                  i === active ? 'translate-x-0 opacity-90' : 'translate-x-2 opacity-0 group-hover:translate-x-0 group-hover:opacity-60'
                }`}
              >
                {c.rail}
              </span>
              <span className={`block h-px bg-pearl transition-all duration-500 ${i === active ? 'w-7 opacity-100' : 'w-3 opacity-45 group-hover:w-5 group-hover:opacity-80'}`} />
            </button>
          </li>
        ))}
      </ol>
    </aside>
  );
}

/** bottom-right chapter counter with a hairline progress (width written per frame by App) */
export const Counter = forwardRef<HTMLDivElement, {active: number}>(function Counter({active}, barRef) {
  return (
    <div className="pointer-events-none fixed bottom-6 right-5 z-20 flex items-center gap-4 md:bottom-9 md:right-[4.2vw]">
      <span className="display halo text-[15px] tabular-nums tracking-[0.06em]">
        {CHAPTERS[active].num}
        <span className="mx-1.5 text-pearl/45">/</span>
        <span className="text-pearl/55">{String(CHAPTERS.length).padStart(2, '0')}</span>
      </span>
      <span className="relative hidden h-px w-24 bg-pearl/22 md:block">
        <span ref={barRef} className="absolute inset-y-0 left-0 block w-full origin-left bg-pearl" style={{transform: 'scaleX(0)'}} />
      </span>
    </div>
  );
});

export const ScrollCue = forwardRef<HTMLDivElement>(function ScrollCue(_, ref) {
  return (
    <div ref={ref} className="pointer-events-none fixed bottom-6 left-5 z-20 flex items-center gap-4 md:bottom-9 md:left-[4.2vw]">
      <span className="relative block h-10 w-px overflow-hidden bg-pearl/25">
        <span className="cue-line absolute inset-0 bg-pearl" />
      </span>
      <span className="halo font-mono text-label uppercase text-pearl/85">Scroll to descend</span>
    </div>
  );
});

/** live altitude / depth of the camera, bottom-left (text + marker written per frame by App) */
export const DepthGauge = forwardRef<HTMLDivElement>(function DepthGauge(_, ref) {
  return (
    <div ref={ref} className="halo pointer-events-none fixed bottom-6 left-5 z-20 flex items-center gap-4 md:bottom-9 md:left-[4.2vw]" style={{opacity: 0}} aria-hidden>
      <span className="relative block h-[60px] w-[7px]">
        {[0, 1, 2, 3, 4, 5, 6].map((i) => (
          <span key={i} className="absolute left-0 h-px bg-pearl/45" style={{top: i * 10, width: i % 3 === 0 ? 7 : 4}} />
        ))}
        <span className="absolute left-0 top-[29px] h-px w-[7px] bg-[#7fb2ff]" />
        <span data-d className="absolute -left-[3px] top-[2px] block h-[5px] w-[5px] rounded-full bg-pearl" />
      </span>
      <span className="flex flex-col gap-1">
        <span data-l className="font-mono text-label uppercase text-pearl/70">Above the surface</span>
        <span data-v className="display text-[19px] tabular-nums tracking-[0.02em]">0.0 m</span>
      </span>
    </div>
  );
});

/** custom cursor: a ring that swells over controls and drops a ripple ring when it moves over the water */
export function Cursor({water}: {water: React.MutableRefObject<boolean>}) {
  const ring = useRef<HTMLDivElement>(null);
  const dot = useRef<HTMLDivElement>(null);
  const [enabled] = useState(() => typeof window !== 'undefined' && matchMedia('(hover: hover) and (pointer: fine)').matches);
  useEffect(() => {
    if (!enabled) return;
    document.body.classList.add('custom-cursor');
    let x = innerWidth / 2;
    let y = innerHeight / 2;
    let rx = x;
    let ry = y;
    let raf = 0;
    let lastRipple = 0;
    let lx = x;
    let ly = y;
    const move = (e: PointerEvent) => {
      x = e.clientX;
      y = e.clientY;
      const t = e.target as HTMLElement | null;
      ring.current?.classList.toggle('hot', !!t?.closest('[data-hot],button,a'));
      const now = performance.now();
      if (water.current && now - lastRipple > 260 && Math.hypot(x - lx, y - ly) > 40 && !t?.closest('[data-hot],button,a')) {
        lastRipple = now;
        lx = x;
        ly = y;
        const r = document.createElement('div');
        r.className = 'cursor-ring';
        r.style.left = `${x}px`;
        r.style.top = `${y}px`;
        document.body.appendChild(r);
        window.setTimeout(() => r.remove(), 1150);
      }
    };
    const loop = () => {
      raf = requestAnimationFrame(loop);
      rx += (x - rx) * 0.2;
      ry += (y - ry) * 0.2;
      if (ring.current) ring.current.style.transform = `translate3d(${rx}px, ${ry}px, 0)`;
      if (dot.current) dot.current.style.transform = `translate3d(${x}px, ${y}px, 0)`;
    };
    window.addEventListener('pointermove', move);
    raf = requestAnimationFrame(loop);
    return () => {
      cancelAnimationFrame(raf);
      window.removeEventListener('pointermove', move);
      document.body.classList.remove('custom-cursor');
    };
  }, [enabled, water]);
  if (!enabled) return null;
  return (
    <>
      <div ref={ring} className="cursor" aria-hidden />
      <div ref={dot} className="cursor-dot" aria-hidden />
    </>
  );
}

export function Loader({progress, ready}: {progress: number; ready: boolean}) {
  return (
    <div
      className={`fixed inset-0 z-50 flex flex-col items-center justify-center bg-[#081634] text-pearl transition-opacity duration-[1200ms] ease-out ${ready ? 'pointer-events-none opacity-0' : 'opacity-100'}`}
      aria-hidden={ready}
    >
      <ScallopMark size={36} className="text-pearl/90" />
      <span className="display mt-5 pl-[0.42em] text-[28px] tracking-[0.42em]">{BRAND}</span>
      <span className="mt-9 h-px w-44 overflow-hidden bg-pearl/15">
        <span className="block h-full bg-pearl/80 transition-[width] duration-500" style={{width: `${Math.round(progress * 100)}%`}} />
      </span>
      <span className="mt-4 font-mono text-label uppercase text-pearl/55">Waiting for slack water</span>
    </div>
  );
}
```

## File: `src/ui/Copy.tsx`

```tsx
import {forwardRef, useState} from 'react';
import {ACCORDS, BRAND, CHAPTERS, NOTES, SIZES, type Chapter} from '../content';

// One fixed copy block per chapter. Opacity / transform / blur are written every frame from scroll
// progress (see App), so React renders these once.

function Eyebrow({children}: {children: React.ReactNode}) {
  return (
    <div className="halo mb-5 flex items-center gap-4 md:mb-7">
      <span className="h-px w-7 bg-pearl/80" />
      <span className="font-mono text-label uppercase text-pearl/90">{children}</span>
    </div>
  );
}

function HeroExtras({onDiscover}: {onDiscover: () => void}) {
  return (
    <div className="mt-8 flex flex-col items-start gap-6 md:mt-10">
      <button data-hot onClick={onDiscover} className="ulink halo pointer-events-auto flex cursor-pointer items-center gap-3 font-mono text-label uppercase text-pearl">
        Discover the scent
        <svg width="10" height="12" viewBox="0 0 10 12" aria-hidden>
          <path d="M5 0v11M1 7l4 4 4-4" fill="none" stroke="currentColor" strokeWidth="1" />
        </svg>
      </button>
      <span className="halo hidden items-center gap-3 font-mono text-label uppercase text-pearl/78 md:flex">
        <svg width="18" height="10" viewBox="0 0 18 10" aria-hidden>
          <ellipse cx="9" cy="5" rx="3" ry="1.6" fill="none" stroke="currentColor" strokeWidth="0.9" />
          <ellipse cx="9" cy="5" rx="8" ry="4.3" fill="none" stroke="currentColor" strokeWidth="0.7" opacity="0.6" />
        </svg>
        Touch the water
      </span>
    </div>
  );
}

function NotesList() {
  return (
    <dl className="mt-8 w-full max-w-[380px] md:mt-10">
      {NOTES.map((n) => (
        <div key={n.tier} className="flex items-baseline gap-6 border-t border-pearl/22 py-3.5 last:border-b">
          <dt className="halo w-14 shrink-0 font-mono text-label uppercase text-pearl/65">{n.tier}</dt>
          <dd className="display halo text-[20px] italic leading-tight">{n.value}</dd>
        </div>
      ))}
    </dl>
  );
}

const Block = forwardRef<HTMLDivElement, {c: Chapter; onDiscover: () => void}>(function Block({c, onDiscover}, ref) {
  const pos = c.place === 'low' ? 'md:bottom-[12vh] md:top-auto' : 'md:top-[27vh] md:bottom-auto';
  return (
    <div
      ref={ref}
      className={`copy-block pointer-events-none fixed inset-x-0 bottom-20 z-10 px-5 md:inset-x-auto md:left-[4.2vw] md:px-0 ${pos}`}
      style={{opacity: c.fadeIn ? 0 : 1}}
    >
      <Eyebrow>{c.eyebrow}</Eyebrow>
      <h2 className="display halo text-display-sm md:text-display">
        {c.line1}
        <br />
        <em>{c.line2}</em>
      </h2>
      <p className="halo mt-5 max-w-[31ch] text-copy text-pearl/92 md:mt-7">{c.body}</p>
      {c.id === 'etale' && <HeroExtras onDiscover={onDiscover} />}
      {c.id === 'notes' && <NotesList />}
    </div>
  );
});

export function CopyBlocks({refs, onDiscover}: {refs: React.MutableRefObject<(HTMLDivElement | null)[]>; onDiscover: () => void}) {
  return (
    <>
      {CHAPTERS.slice(0, 5).map((c, i) => (
        <Block
          key={c.id}
          c={c}
          onDiscover={onDiscover}
          ref={(el) => {
            refs.current[i] = el;
          }}
        />
      ))}
    </>
  );
}

/**
 * The shop card: a warm pearl panel that frames the flacon (left) and the details (right). This element only
 * marks out the rectangle — the panel itself is painted into the WebGL scene behind the flacon (see engine/card.ts),
 * so the crystal refracts it and the flacon casts its shadow on it.
 */
export const Shop = forwardRef<HTMLDivElement, {contentRef: React.Ref<HTMLDivElement>; onAdd: () => void}>(function Shop({contentRef, onAdd}, ref) {
  const [size, setSize] = useState(SIZES[0].id);
  const [added, setAdded] = useState(false);
  const cur = SIZES.find((s) => s.id === size)!;
  return (
    <section
      ref={ref}
      aria-label={`${BRAND}, Eau de Parfum`}
      className="pointer-events-none fixed inset-x-[4vw] bottom-[3vh] top-[9vh] z-10 md:inset-x-auto md:bottom-[10vh] md:left-[13vw] md:right-[6.5vw] md:top-[13vh]"
      style={{visibility: 'hidden'}}
    >
      <div ref={contentRef} className="absolute inset-0 text-ink" style={{opacity: 0}}>
        <p className="absolute bottom-[6%] left-[4.5%] hidden font-mono text-[9.5px] uppercase leading-relaxed tracking-[0.16em] text-ink/50 md:block">
          Hand-cut crystal sphere
          <br />
          Fluted gold cap · refillable
        </p>
        <div className="absolute inset-x-0 bottom-0 top-[35vh] flex items-end px-6 pb-6 md:inset-y-0 md:left-[46%] md:right-0 md:items-center md:px-[3.4vw] md:pb-0">
          <div className="w-full max-w-[34rem]">
            <div className="flex flex-wrap items-center justify-between gap-x-6 gap-y-1 font-mono text-label uppercase text-ink/60">
              <span className="whitespace-nowrap">N°01 — Eau de parfum</span>
              <span className="hidden whitespace-nowrap md:inline">18% · 50 / 100 ml</span>
            </div>
            <h2 className="display mt-3 text-[42px] leading-none tracking-[0.01em] md:mt-5 md:text-[60px]">Étale</h2>
            <p className="display mt-1.5 text-[17px] italic text-ink/65 md:mt-2 md:text-[20px]">the hush between tides</p>
            <p className="mt-3 text-copy text-ink/80 md:mt-5">Sea spray and white orris over warm driftwood. Mineral and luminous, worn close to the skin.</p>
            <dl className="mt-5 hidden space-y-2.5 md:block">
              {ACCORDS.map((a) => (
                <div key={a.name} className="flex items-center gap-4">
                  <dt className="w-16 font-mono text-[9.5px] uppercase tracking-[0.18em] text-ink/60">{a.name}</dt>
                  <dd className="relative h-px flex-1 bg-ink/14">
                    <span className="absolute inset-y-[-0.5px] left-0 bg-ink/80" style={{width: `${a.share}%`}} />
                  </dd>
                  <span className="w-8 text-right font-mono text-[9.5px] text-ink/50">{a.share}</span>
                </div>
              ))}
            </dl>
            <div className="pointer-events-auto mt-5 grid grid-cols-2 gap-2 md:mt-7" role="radiogroup" aria-label="Size">
              {SIZES.map((s) => (
                <button
                  key={s.id}
                  data-hot
                  role="radio"
                  aria-checked={s.id === size}
                  aria-pressed={s.id === size}
                  onClick={() => setSize(s.id)}
                  className="chip-ink flex cursor-pointer items-baseline justify-between rounded-[10px] px-4 py-3 text-left"
                >
                  <span className="font-mono text-[10.5px] uppercase tracking-[0.12em]">{s.label}</span>
                  <span className="display text-[20px] tabular-nums">€{s.price}</span>
                </button>
              ))}
            </div>
            <button
              data-hot
              onClick={() => {
                onAdd();
                setAdded(true);
                window.setTimeout(() => setAdded(false), 1700);
              }}
              className="tide-btn tide-ink pointer-events-auto mt-2.5 flex w-full cursor-pointer items-center justify-between rounded-[10px] px-5 py-4 font-mono text-[11px] uppercase tracking-[0.16em]"
            >
              <span>{added ? 'Added — thank you' : 'Add to bag'}</span>
              <span className="flex items-center gap-3">
                €{cur.price}
                <svg className="arrow" width="11" height="11" viewBox="0 0 11 11" aria-hidden>
                  <path d="M1 10L10 1M3 1h7v7" fill="none" stroke="currentColor" strokeWidth="1.1" />
                </svg>
              </span>
            </button>
            <p className="mt-3.5 font-mono text-[9.5px] uppercase leading-relaxed tracking-[0.14em] text-ink/45">A fragrance concept — checkout is not available.</p>
          </div>
        </div>
      </div>
    </section>
  );
});
```

## File: `src/App.tsx`

```tsx
import Lenis from 'lenis';
import {Component, useCallback, useEffect, useMemo, useRef, useState, type ReactNode} from 'react';
import {Ambience} from './audio';
import {BRAND, CHAPTERS, ENGRAVE_SUB, SCROLL_VH, blockState, chapterAt} from './content';
import {Engine} from './engine/Engine';
import {Counter, Cursor, DepthGauge, Loader, Nav, Rail, ScrollCue} from './ui/Chrome';
import {CopyBlocks, Shop} from './ui/Copy';

class Boundary extends Component<{children: ReactNode}, {failed: boolean}> {
  state = {failed: false};
  static getDerivedStateFromError() {
    return {failed: true};
  }
  componentDidCatch(e: unknown) {
    console.error('[etale]', e);
  }
  render() {
    if (this.state.failed) return <Fallback />;
    return this.props.children;
  }
}

function Fallback() {
  return (
    <div className="fixed inset-0 z-[60] flex flex-col items-center justify-center gap-4 bg-[#081634] p-8 text-center">
      <span className="display text-[26px] tracking-[0.4em]">{BRAND}</span>
      <p className="max-w-sm text-copy text-pearl/75">This experience needs WebGL 2. Please open it in a current version of Chrome, Edge, Safari or Firefox.</p>
    </div>
  );
}

export default function App() {
  return (
    <Boundary>
      <Experience />
    </Boundary>
  );
}

function Experience() {
  const hostRef = useRef<HTMLDivElement>(null);
  const blocks = useRef<(HTMLDivElement | null)[]>([]);
  const cueRef = useRef<HTMLDivElement>(null);
  const gaugeRef = useRef<HTMLDivElement>(null);
  const barRef = useRef<HTMLDivElement>(null);
  const lensRef = useRef<HTMLDivElement>(null);
  const shopContent = useRef<HTMLDivElement>(null);
  const lenisRef = useRef<Lenis | null>(null);
  const onWater = useRef(true);
  const [loadP, setLoadP] = useState(0);
  const [ready, setReady] = useState(false);
  const [failed, setFailed] = useState(false);
  const [active, setActive] = useState(0);
  const [bag, setBag] = useState(0);
  const [bump, setBump] = useState(0);
  const [sound, setSound] = useState(false);
  const audio = useMemo(() => new Ambience(), []);

  const jump = useCallback((p: number) => {
    const max = document.documentElement.scrollHeight - window.innerHeight;
    const y = p * max;
    if (lenisRef.current) lenisRef.current.scrollTo(y, {duration: 2.2, easing: (t) => 1 - Math.pow(1 - t, 3)});
    else window.scrollTo({top: y, behavior: 'smooth'});
  }, []);

  useEffect(() => {
    const host = hostRef.current!;
    // a fresh canvas per mount: StrictMode mounts → cleans up → mounts again in dev
    const canvas = document.createElement('canvas');
    canvas.setAttribute('role', 'img');
    canvas.setAttribute('aria-label', `${BRAND}: a crystal flacon in an ivory scallop, floating on sunlit water`);
    host.appendChild(canvas);
    let engine: Engine;
    try {
      engine = new Engine(canvas);
    } catch (e) {
      console.warn('[etale] WebGL unavailable', e);
      setFailed(true);
      canvas.remove();
      return;
    }
    engine.onEvent = (e) => {
      if (e === 'open') audio.chime();
      if (e === 'splash') audio.bubbles();
    };
    const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
    const lenis = reduce ? null : new Lenis({lerp: 0.08, smoothWheel: true, wheelMultiplier: 0.85});
    lenisRef.current = lenis;
    const maxScroll = () => Math.max(1, document.documentElement.scrollHeight - window.innerHeight);
    const progress = () => (lenis ? lenis.scroll : window.scrollY) / maxScroll();

    let alive = true;
    let raf = 0;
    let shown = -1;
    let lastUnder = -1;
    const loop = (now: number) => {
      raf = requestAnimationFrame(loop);
      lenis?.raf(now);
      engine.setProgress(progress());
      if (!engine.ready) return;
      engine.tick(now);
      const p = engine.p;
      for (let i = 0; i < 5; i++) {
        const el = blocks.current[i];
        if (!el) continue;
        const {a, y} = blockState(CHAPTERS[i], p);
        el.style.opacity = a.toFixed(3);
        el.style.transform = `translate3d(0, ${y.toFixed(1)}px, 0)`;
        el.style.filter = a < 0.995 ? `blur(${((1 - a) * 7).toFixed(2)}px)` : 'none';
        el.style.visibility = a < 0.002 ? 'hidden' : 'visible';
      }
      // shop lens: the glass grows in (engine reads its rect), the copy follows
      const lens = lensRef.current;
      const lensOn = engine.frame.lens;
      if (lens) {
        lens.style.visibility = lensOn > 0.001 ? 'visible' : 'hidden';
        lens.style.transform = `scale(${(0.94 + 0.06 * lensOn).toFixed(4)})`;
        if (lensOn > 0.001) {
          const r = lens.getBoundingClientRect();
          engine.setCard(r.left, r.top, r.width, r.height, 22);
        }
        const s = blockState(CHAPTERS[5], p);
        if (shopContent.current) {
          shopContent.current.style.opacity = s.a.toFixed(3);
          shopContent.current.style.transform = `translate3d(0, ${(s.y * 0.6).toFixed(1)}px, 0)`;
          shopContent.current.style.filter = s.a < 0.995 ? `blur(${((1 - s.a) * 6).toFixed(2)}px)` : 'none';
        }
      }
      if (cueRef.current) cueRef.current.style.opacity = String(Math.max(0, 1 - p / 0.05));
      const g = gaugeRef.current;
      if (g) {
        const y = engine.camera.position.y;
        g.style.opacity = String(Math.min(1, Math.max(0, (p - 0.05) / 0.04)) * (1 - Math.min(1, Math.max(0, (p - 0.86) / 0.04))));
        const val = g.querySelector<HTMLElement>('[data-v]');
        const lab = g.querySelector<HTMLElement>('[data-l]');
        const dot = g.querySelector<HTMLElement>('[data-d]');
        if (val) val.textContent = `${Math.abs(y).toFixed(1)} m`;
        if (lab) lab.textContent = y >= 0 ? 'Above the surface' : 'Below the surface';
        if (dot) dot.style.transform = `translateY(${((1 - Math.min(1, Math.max(0, (y + 3) / 15))) * 52).toFixed(1)}px)`;
      }
      if (barRef.current) barRef.current.style.transform = `scaleX(${p.toFixed(4)})`;
      onWater.current = p < 0.64;
      if (Math.abs(engine.submerged - lastUnder) > 0.01) {
        lastUnder = engine.submerged;
        audio.setUnder(engine.submerged);
      }
      const ch = chapterAt(p);
      if (ch !== shown) {
        shown = ch;
        setActive(ch);
      }
    };
    raf = requestAnimationFrame(loop);

    engine
      .init(setLoadP, BRAND, ENGRAVE_SUB)
      .then(() => {
        if (!alive) return;
        setReady(true);
        const q = new URLSearchParams(location.search);
        const start = q.get('p');
        if (start) {
          const p = Math.min(1, Math.max(0, parseFloat(start)));
          window.scrollTo(0, p * maxScroll());
          lenis?.scrollTo(p * maxScroll(), {immediate: true});
          engine.p = engine.target = p;
        }
      })
      .catch((err) => {
        console.error(err);
        if (alive) setFailed(true);
      });

    const onResize = () => engine.resize();
    const onMove = (e: PointerEvent) => {
      const r = canvas.getBoundingClientRect();
      engine.setPointer(((e.clientX - r.left) / r.width) * 2 - 1, -(((e.clientY - r.top) / r.height) * 2 - 1), e.pointerType === 'mouse' || e.pointerType === 'pen' || e.buttons > 0);
    };
    const onLeave = () => engine.setPointer(0, 0, false);
    const onDown = (e: PointerEvent) => {
      if ((e.target as HTMLElement | null)?.closest('button,a,[data-hot]')) return;
      onMove(e);
      engine.tap();
    };
    window.addEventListener('resize', onResize);
    window.addEventListener('pointermove', onMove);
    window.addEventListener('pointerdown', onDown);
    document.documentElement.addEventListener('pointerleave', onLeave);
    return () => {
      alive = false;
      cancelAnimationFrame(raf);
      window.removeEventListener('resize', onResize);
      window.removeEventListener('pointermove', onMove);
      window.removeEventListener('pointerdown', onDown);
      document.documentElement.removeEventListener('pointerleave', onLeave);
      lenis?.destroy();
      lenisRef.current = null;
      engine.dispose();
      canvas.remove();
    };
  }, [audio]);

  return (
    <>
      <div ref={hostRef} className="stage" />
      <main className="relative z-0" style={{height: `${SCROLL_VH}vh`}}>
        <h1 className="sr-only">{BRAND} — Eau de Parfum N°01. A crystal flacon kept in a scallop shell.</h1>
      </main>
      <Nav bag={bag} bump={bump} sound={sound} onSound={() => setSound(audio.toggle())} onJump={jump} />
      <Rail active={active} onJump={jump} />
      <CopyBlocks refs={blocks} onDiscover={() => jump(CHAPTERS[1].anchor)} />
      <Shop
        ref={lensRef}
        contentRef={shopContent}
        onAdd={() => {
          setBag((b) => b + 1);
          setBump((b) => b + 1);
        }}
      />
      <ScrollCue ref={cueRef} />
      <DepthGauge ref={gaugeRef} />
      <Counter ref={barRef} active={active} />
      <Cursor water={onWater} />
      {failed && <Fallback />}
      <Loader progress={loadP} ready={ready} />
    </>
  );
}
```

## Design notes (context, not instructions to change anything)

- **One camera move, one progress value.** `App.tsx` turns the scroll position into `p` (0 → 1 over the 1100vh page) and `timeline.ts` maps `p` onto tracks: camera elevation, distance and target, the valve angle, the sphere's height and depth, the floor depth (3.2 → 16 units as the pool becomes open sea), day → dusk, the card's `lens` amount and more. The camera is an orbit rig plus a `setViewOffset` lens shift (which slides the subject right of the copy, and into the card's left half at the end) plus a little cursor parallax. The copy blocks fade on their own windows in `content.ts`, so text and picture are tuned independently. `?p=0.73` in the URL opens the page at that progress.
- **The over-under split falls out of one pass.** Every material calls `waterVolume()` from `glsl.ts`, which fogs only the submerged part of the view ray. Each ray starts at a "dome port" `uPortT` in front of the camera, so as the camera crosses the surface the frame divides itself along the waterline with no second render. From below, the water surface shows Snell's window and total internal reflection of the underwater world.
- **The caustics are a focusing field, not a texture.** `caustics.ts` renders a 768² map where each texel is `1/|det(I + F·∇∇h)|` at the surface point that lights it: `h` is nine directional waves with an analytic Hessian plus the ripple sim, with a slight per-channel focus for dispersion. That gives smooth, sharp filaments instead of the facets of a refracted mesh. The same map lights the floor, the submerged hull, the underside of the surface and the light shafts.
- **The sphere is ray-traced.** `orb.ts` traces each pixel through thick glass, into a cavity of liquid and air, and back out, with a per-channel IOR (dispersion), one total-internal-reflection bounce, and the background read back from the scene render through a depth-refined screen-space lookup. The liquid level is world-up followed by a slightly underdamped spring, so the champagne sloshes when the sphere turns with the camera. Every heavy helper has **one call site** and the loop bound `uSteps` is a uniform: on Windows the ANGLE / D3D compiler unrolls and inlines everything otherwise, and the shader took about 9 s to compile before that rule.
- **The glass card is painted into the scene, not layered over it.** `card.ts` draws the frosted card after the main pass and before the sphere is composited: the live sea blurred from the scene render's mip chain at lod 4.3, a warm pearl tint (`uCardTint` 0.52), a highlight, sheen, a refracting bevel, a rim light and the flacon's shadow and light spot. Because the sphere is drawn after it, the sphere refracts the card. The rect comes from the DOM `<section>` in `ui/Copy.tsx`, so the HTML text and the painted glass always line up. The gold cap and collar live on `LAYER_ORB` for the same reason: on the default layer the card painted over them.
- **Products are lit like products.** `uProduct` (0.55 × submerged + 0.45 × card, at most 0.92) lets the sphere and the gold skip that share of the water tint, so the liquid reads champagne and the gold reads gold even at depth. The shafts' `uShaftK` of 0.06 is a scattering coefficient; at 0.9 the whole deep turns milky.
- **Performance and fallbacks.** Device pixel ratio is capped at 1.5 and adapts down when frames run long. The scene renders into a half-float, 4× MSAA target with a depth texture, then a compose pass, five-level bloom and a Khronos Neutral tone map. With `prefers-reduced-motion` the drift, bob and swell run at a quarter strength. If WebGL fails, or React throws, an ultramarine screen with the wordmark and a note that the page needs WebGL 2 replaces the film.
