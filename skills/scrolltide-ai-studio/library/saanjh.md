# saanjh — Udaipur Lake-Palace Travel Hero Rebuild Prompt

> One-shot prompt for an AI code generator (Claude Code, Cursor, v0, Bolt, etc.). Paste this entire file as a single prompt into an empty directory. It contains the exact, complete source of every file in the project — follow it literally and the result is pixel-for-pixel the original.

## What this project is

**saanjh** is a one-screen, no-scroll **travel hero** for a small-group journey company in Rajasthan, set at dusk on Lake Pichola in Udaipur. One **WebGL2** canvas fills the window with a painted, living scene: a rose-and-teal evening sky over the Aravalli hills and a hill fort, a **white marble lake palace** with domes and chhatris standing on still turquoise water, a canopied boat with a boatman crossing slowly in front of it, a woman in a saffron sari sitting on the ghat steps at the bottom left beside two brass pots and a pair of sandals, and a **bougainvillea** branch hanging in from the top right. The giant word **"UDAIPUR"** in plum Bodoni Moda stands **behind** the palace, with the central dome overlapping the lower third of the letters. On load each letter **rises from behind the roof parapet** in a stagger. Under its left edge sits a small label, "उदयपुर · CITY OF LAKES · EST. 1559", lifted off the scene by a soft ivory glow. The lake is a **live wave simulation**. The pointer leaves a wake as it moves over the water, a fish rises every few seconds, the boat's bow and stern draw a wake behind it, and the palace and boat are **reflected** in the water, wobbling with every ripple. Magenta **bracts fall** from the bougainvillea, tumble, land on the lake and float before fading. The branch sways in the wind and rustles when the cursor brushes through it. **Clicking the lake floats a diya**, a little clay lamp with a flickering flame that bobs on the water and lays a streak of light across it. **Clicking the palace** sends a flock of ten **pigeons** looping around the domes, a sortie that also happens on its own every half minute or so. Every layer moves with the pointer at its own depth. The nav carries an arch-and-sun mark with an italic "saanjh" wordmark. In the middle is a glass **live chip**: "Udaipur 24.58° N", the current India time, a small sun arc showing how far the sun is through its day, and a line computed from Udaipur's real sunrise and sunset ("Golden hour in 1 h 12 m", "Saanjh · the sun just set", "Sunrise 07:00"). On the right are "Journeys / Stays / Journal" and a plum "Plan a journey →" pill. At the bottom: a caption, "◦ GANGAUR GHAT, LAKE PICHOLA", at the left, and a glass button in the centre, "Tap the lake to float a diya", which floats one for keyboard users and then counts them ("5 diyas afloat · make a wish"). With reduced motion the scene is a calm still. Without WebGL2 it falls back to the same composition as plain images.

## Reproduce this exactly

The goal is a **byte-identical rebuild**, not an interpretation. Every file below is the real, final source of a shipped project. Write each one out verbatim.

- **Do not "improve" anything.** Not a constant in `src/scene/layout.ts` (`PAL_BASE`, `CAP_H`, `OVER`, `BOAT_LINE`), not a depth in `PAR` in `src/scene/engine.ts`, not a number in `src/scene/layers.json`, not a line of GLSL in `src/scene/shaders.ts`, not the wave constants in `src/scene/ripples.ts`.
- **Do not substitute libraries or approaches.** There is no three.js, no PixiJS, no other WebGL or animation library, and no video. All of the drawing is raw **WebGL2** with the four small shader programs in `src/scene/shaders.ts` and the helpers in `src/scene/gl.ts`. The wave simulation runs on the CPU in `src/scene/ripples.ts` and is uploaded as a texture every frame. The pigeons and the diya are drawn in code onto 2D canvases (`src/scene/atlas.ts`), and the headline is rendered with the 2D canvas API into a texture (`src/scene/word.ts`).
- **Use the versions in `package.json` as written.**
- **Do not add files.** The complete file list is exactly what appears under **File:** below, plus the six downloaded images in `public/img/`. There is no `vite-env.d.ts` (`tsconfig.json` pulls in `vite/client` through `types`) and no favicon file (the icon is an inline SVG data URI in `index.html`).
- **Keep the comments.**
- If a scaffolding tool generates boilerplate (`App.css`, the Vite SVG logos, a starter `App.tsx`, a `README.md`, `tsconfig.app.json` / `tsconfig.node.json`, an ESLint config, files in `public/`), **delete it** rather than merging it in.

## Tech stack (required — do not substitute)

- Vite 6 + React 19 + **TypeScript** (`npm run lint` is `tsc --noEmit`)
- `@vitejs/plugin-react`: the React plugin
- Tailwind CSS v4 via the **`@tailwindcss/vite`** plugin. There is **no** `tailwind.config.js`. The colours and fonts live in `@theme` in `src/index.css`, alongside plain CSS for the nav, the chip, the word label, the caption, the diya button, the entrance and the responsive rules.
- Raw **WebGL2** (GLSL ES 3.00) for the scene, with a CPU wave simulation uploaded as an `R16F` height map.
- Fonts from npm via Fontsource, bundled by Vite (no Google Fonts link): **Bodoni Moda** variable (`standard.css` and `standard-italic.css`), **Jost** variable (`wght.css`) and **Tiro Devanagari Hindi** (`devanagari-400.css`).
- The dependency list in `package.json` below is complete and exact — do not add, remove, or substitute a package.

### package.json

```json
{
  "name": "saanjh",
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
    "@fontsource-variable/jost": "^5.3.0",
    "@fontsource/tiro-devanagari-hindi": "^5.3.0",
    "react": "^19.3.1",
    "react-dom": "^19.3.1"
  },
  "devDependencies": {
    "@tailwindcss/vite": "^4.3.5",
    "@types/react": "^19.3.0",
    "@types/react-dom": "^19.3.0",
    "@vitejs/plugin-react": "^5.2.0",
    "tailwindcss": "^4.3.5",
    "typescript": "~5.8.2",
    "vite": "^6.4.6"
  }
}
```

## Assets — download them, do not hotlink

The scene is built from six painted WebP layers. They are in one zip (about 1 MB) that already contains the `img/` folder, so it unpacks straight into `public/`.

```bash
mkdir -p public
curl -L -o media.zip "https://pub-1e5b4001b36b47e28e6a2fb775966a79.r2.dev/prompt-assets/saanjh/media.zip"
unzip -q media.zip -d public/
rm media.zip
```

When you are done, `public/img/` holds:

- `sky-lake.webp` (1536 × 1024): the full background plate, sky, hills, fort and lake. The shoreline is at frame y 617 (`plate.horizon` in `layers.json`).
- `palace.webp` (1502 × 846): the lake palace, cut out.
- `boat.webp` (1503 × 744): the canopied boat and boatman, cut out.
- `steps.webp` (711 × 499): the ghat steps with the woman, the brass pots and the sandals.
- `bougainvillea.webp` (906 × 567): the branch at the top right.
- `bract.webp` (53 × 60): one falling bract, used as the particle sprite.

`src/scene/layers.json` holds each layer's crop box in the 1536 × 1024 frame, plus the palace's plinth, parapet and dome lines, the bougainvillea's trunk anchor and the points bracts fall from. Its numbers were measured off these exact files.

**The download URL above must not appear anywhere in the project you generate.** The page loads every image from `/img/`.

## Steps to build

1. Scaffold a new Vite React TypeScript project named `saanjh`, then delete every file the scaffolder generated under `src/` and `public/`, plus any ESLint config and the extra `tsconfig.app.json` / `tsconfig.node.json`.
2. Write `package.json` exactly as given above and install with it.
3. Download and unpack the images as shown under **Assets**.
4. Write `index.html`, `vite.config.ts`, `tsconfig.json`, `.gitignore` and everything under `src/` with the exact contents below. `src/scene/engine.ts` and `src/scene/shaders.ts` are long; write them out character for character, because one changed constant moves a reflection off its waterline or slides the word out from behind the domes.
5. Run `npm run dev`. Watch the letters of UDAIPUR rise from behind the palace roof. Move the pointer across the lake (it leaves a wake, and the reflections wobble), brush it through the bougainvillea, click the lake a few times to float diyas, click the palace to send the pigeons round, and press the bottom button. Resize from a wide window down to phone width: the word should always clear the nav and stay behind the domes. Then run `npm run lint` and `npm run build`; both must finish without errors.

## File: `index.html`

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
    <title>saanjh · Udaipur, seven slow days on the lakes</title>
    <meta
      name="description"
      content="Small-group slow journeys to Udaipur: sunset boats past the palace ghats, haveli courtyard suppers and lakeside rooms that wake to temple bells."
    />
    <meta name="theme-color" content="#8db3b0" />
    <link rel="preload" as="image" href="/img/sky-lake.webp" />
    <link rel="preload" as="image" href="/img/palace.webp" />
    <link
      rel="icon"
      href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='9' fill='%2335263f'/%3E%3Cpath d='M8 27V15c0-2 1-3 2.3-3.1.2-1.8 1.4-2.8 2.8-2.6.6-2 1.8-3 2.9-4 1.1 1 2.3 2 2.9 4 1.4-.2 2.6.8 2.8 2.6 1.3.1 2.3 1.1 2.3 3.1v12' fill='none' stroke='%23f6eddc' stroke-width='1.6'/%3E%3Cpath d='M11.5 22a4.5 4.5 0 0 1 9 0' fill='%23e8a33a'/%3E%3C/svg%3E"
    />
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
  "name": "saanjh",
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
    "@fontsource-variable/jost": "^5.3.0",
    "@fontsource/tiro-devanagari-hindi": "^5.3.0",
    "react": "^19.3.1",
    "react-dom": "^19.3.1"
  },
  "devDependencies": {
    "@tailwindcss/vite": "^4.3.5",
    "@types/react": "^19.3.0",
    "@types/react-dom": "^19.3.0",
    "@vitejs/plugin-react": "^5.2.0",
    "tailwindcss": "^4.3.5",
    "typescript": "~5.8.2",
    "vite": "^6.4.6"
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
  build: {target: 'es2020'},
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
    "noFallthroughCasesInSwitch": true,
    "types": ["vite/client"]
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
import '@fontsource-variable/bodoni-moda/standard.css';
import '@fontsource-variable/bodoni-moda/standard-italic.css';
import '@fontsource-variable/jost/wght.css';
import '@fontsource/tiro-devanagari-hindi/devanagari-400.css';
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
  --font-display: 'Bodoni Moda Variable', 'Bodoni Moda', Didot, serif;
  --font-sans: 'Jost Variable', 'Jost', system-ui, sans-serif;
  --font-deva: 'Tiro Devanagari Hindi', serif;
  --color-plum: #35263f;
  --color-plum-2: #5b3e56;
  --color-ivory: #f6eddc;
  --color-marigold: #e8a33a;
  --color-saffron: #f3c77d;
  --color-lake: #12343a;
}

@layer base {
  html,
  body,
  #root {
    height: 100%;
  }
  html {
    scrollbar-width: none;
  }
  html::-webkit-scrollbar {
    display: none;
  }
  body {
    margin: 0;
    overflow: hidden;
    background: #8db3b0;
    color: var(--color-plum);
    font-family: var(--font-sans);
    -webkit-font-smoothing: antialiased;
    text-rendering: optimizeLegibility;
  }
  a {
    color: inherit;
    text-decoration: none;
  }
  :focus-visible {
    outline: 2px solid var(--color-marigold);
    outline-offset: 3px;
    border-radius: 6px;
  }
}

/* ── hero frame ─────────────────────────────────────────────────────────────────────────────── */
.hero {
  --u: min(1vw, 1.7778svh);
  --ease: cubic-bezier(0.2, 0.8, 0.2, 1);
  position: relative;
  height: 100svh;
  overflow: hidden;
  isolation: isolate;
  background: #f4ead8;
}
.scene,
.scene-canvas,
.fallback {
  position: absolute;
  inset: 0;
}
.scene-canvas {
  display: block;
  touch-action: manipulation;
  cursor: default;
}
.fallback img {
  position: absolute;
  max-width: none;
}
.fallback-word {
  position: absolute;
  transform: translateX(-50%);
  font-family: var(--font-display);
  font-weight: 520;
  line-height: 0.69;
  letter-spacing: 0.05em;
  color: #3d2c47;
  white-space: nowrap;
}

/* ── nav ────────────────────────────────────────────────────────────────────────────────────── */
.nav {
  position: absolute;
  inset: 0 0 auto;
  z-index: 5;
  display: grid;
  grid-template-columns: 1fr auto 1fr;
  align-items: center;
  gap: 24px;
  padding: 22px clamp(20px, 3.2vw, 48px) 0;
  pointer-events: none;
}
.nav > * {
  pointer-events: auto;
}
.brand {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  justify-self: start;
  color: var(--color-plum);
}
.brand-mark {
  width: 26px;
  height: 30px;
  transition: transform 0.6s var(--ease);
}
.brand:hover .brand-mark {
  transform: translateY(-2px) rotate(-3deg);
}
.brand-word {
  font-family: var(--font-display);
  font-style: italic;
  font-weight: 500;
  font-size: 27px;
  letter-spacing: -0.01em;
  line-height: 1;
  transform: translateY(-2px);
}

.chip {
  display: inline-flex;
  align-items: center;
  gap: 12px;
  height: 38px;
  padding: 0 16px;
  border-radius: 999px;
  font-size: 12.5px;
  font-weight: 450;
  letter-spacing: 0.02em;
  color: var(--color-plum);
  background: rgba(246, 237, 220, 0.34);
  border: 1px solid rgba(246, 237, 220, 0.5);
  backdrop-filter: blur(10px) saturate(1.15);
  -webkit-backdrop-filter: blur(10px) saturate(1.15);
  box-shadow: 0 1px 0 rgba(255, 255, 255, 0.35) inset, 0 10px 30px -18px rgba(53, 38, 63, 0.45);
  white-space: nowrap;
}
.chip-dim {
  opacity: 0.58;
}
.chip-sep {
  width: 1px;
  height: 14px;
  background: currentColor;
  opacity: 0.22;
}
.chip-time {
  font-variant-numeric: tabular-nums;
}
.sun-arc {
  width: 30px;
  height: 16px;
  margin-right: -4px;
}
.sun-dot {
  fill: var(--color-marigold);
  filter: drop-shadow(0 0 3px rgba(232, 163, 58, 0.8));
}
.sun-dot.is-down {
  fill: var(--color-plum-2);
  filter: none;
}

.nav-right {
  justify-self: end;
  display: flex;
  align-items: center;
  gap: 28px;
}
.links {
  display: flex;
  gap: 24px;
  font-size: 14.5px;
  font-weight: 450;
  letter-spacing: 0.01em;
}
.links a {
  position: relative;
  padding: 6px 0;
}
.links a::after {
  content: '';
  position: absolute;
  left: 0;
  right: 0;
  bottom: 2px;
  height: 1px;
  background: currentColor;
  transform: scaleX(0);
  transform-origin: right;
  transition: transform 0.45s var(--ease);
}
.links a:hover::after {
  transform: scaleX(1);
  transform-origin: left;
}
.plan {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  height: 42px;
  padding: 0 18px 0 20px;
  border-radius: 999px;
  background: var(--color-plum);
  color: var(--color-ivory);
  font-size: 14px;
  font-weight: 500;
  letter-spacing: 0.01em;
  transition: background 0.4s var(--ease), transform 0.4s var(--ease);
}
.plan svg {
  width: 15px;
  height: 15px;
  transition: transform 0.45s var(--ease);
}
.plan:hover {
  background: #4a3554;
}
.plan:hover svg {
  transform: translateX(3px);
}

/* ── headline companions ────────────────────────────────────────────────────────────────────── */
.word-label {
  position: absolute;
  z-index: 2;
  left: var(--word-l, 6vw);
  top: calc(var(--word-base, 40svh) + 12px);
  display: flex;
  align-items: baseline;
  gap: 12px;
  color: var(--color-plum);
  /* no plate behind it: a soft ivory glow lifts the plum off the haze, the hills or the white domes */
  text-shadow:
    0 0 1px rgba(250, 243, 230, 1),
    0 0 3px rgba(250, 243, 230, 0.95),
    0 0 12px rgba(250, 243, 230, 0.9),
    0 0 28px rgba(250, 243, 230, 0.7);
  pointer-events: none;
  transform: translate(var(--wpx, 0), var(--wpy, 0));
  opacity: 0;
}
.deva {
  font-family: var(--font-deva);
  font-size: clamp(17px, calc(var(--u) * 1.45), 26px);
  line-height: 1;
}
.word-meta {
  font-size: 11.5px;
  font-weight: 600;
  letter-spacing: 0.2em;
  text-transform: uppercase;
  color: var(--color-plum);
}

.caption {
  position: absolute;
  z-index: 2;
  left: clamp(20px, 3.2vw, 48px);
  bottom: clamp(20px, 3.4svh, 36px);
  display: flex;
  align-items: center;
  gap: 10px;
  margin: 0;
  font-size: 11.5px;
  font-weight: 500;
  letter-spacing: 0.18em;
  text-transform: uppercase;
  color: #3a2a2a;
  opacity: 0;
  pointer-events: none;
}
.caption-dot {
  width: 7px;
  height: 7px;
  border-radius: 50%;
  border: 1.4px solid currentColor;
}

/* ── diya button ────────────────────────────────────────────────────────────────────────────── */
.diya-btn {
  position: absolute;
  z-index: 3;
  left: 50%;
  bottom: clamp(20px, 3.4svh, 36px);
  display: inline-flex;
  align-items: center;
  gap: 10px;
  height: 40px;
  padding: 0 16px 0 8px;
  border: 1px solid rgba(246, 237, 220, 0.28);
  border-radius: 999px;
  background: rgba(14, 38, 42, 0.38);
  backdrop-filter: blur(10px);
  -webkit-backdrop-filter: blur(10px);
  color: var(--color-ivory);
  font: 450 13px/1 var(--font-sans);
  letter-spacing: 0.02em;
  cursor: pointer;
  opacity: 0;
  transform: translate(-50%, 10px);
  transition: background 0.4s var(--ease), border-color 0.4s var(--ease);
}
.diya-btn:hover {
  background: rgba(14, 38, 42, 0.55);
  border-color: rgba(243, 199, 125, 0.55);
}
.diya-ico {
  display: grid;
  place-items: center;
  width: 26px;
  height: 26px;
  border-radius: 50%;
  background: rgba(232, 163, 58, 0.16);
  color: #c9703c;
}
.diya-ico svg {
  width: 17px;
  height: 17px;
}
.diya-ico .flame {
  fill: var(--color-saffron);
  transform-origin: 50% 85%;
  animation: flicker 1.6s ease-in-out infinite;
}
.diya-btn[data-lit] .diya-ico {
  background: rgba(232, 163, 58, 0.3);
  box-shadow: 0 0 18px rgba(232, 163, 58, 0.45);
}
@keyframes flicker {
  0%,
  100% {
    transform: scale(1, 1) skewX(0deg);
  }
  30% {
    transform: scale(0.92, 1.08) skewX(-4deg);
  }
  60% {
    transform: scale(1.04, 0.94) skewX(3deg);
  }
}

/* ── entrance ───────────────────────────────────────────────────────────────────────────────── */
.nav {
  opacity: 0;
  transform: translateY(-8px);
}
.hero[data-ready] .nav {
  opacity: 1;
  transform: none;
  transition: opacity 0.9s var(--ease) 0.2s, transform 0.9s var(--ease) 0.2s;
}
.hero[data-ready] .word-label {
  opacity: 1;
  transition: opacity 1s var(--ease) 1.5s;
}
.hero[data-ready] .caption {
  opacity: 0.85;
  transition: opacity 1s var(--ease) 1.2s;
}
.hero[data-ready] .diya-btn {
  opacity: 1;
  transform: translate(-50%, 0);
  transition: opacity 0.8s var(--ease) 2.4s, transform 0.8s var(--ease) 2.4s, background 0.4s var(--ease), border-color 0.4s var(--ease);
}

/* ── responsive ─────────────────────────────────────────────────────────────────────────────── */
@media (max-width: 1180px) {
  .links {
    display: none;
  }
}
@media (max-width: 1000px) {
  .caption {
    display: none;
  }
  .chip-line,
  .sun-arc,
  .chip-sep-sun {
    display: none;
  }
}
@media (max-width: 760px) {
  .nav {
    grid-template-columns: 1fr auto;
    padding-top: 16px;
  }
  .chip {
    display: none;
  }
  .plan {
    height: 38px;
    padding: 0 14px 0 16px;
    font-size: 13px;
  }
  .word-label {
    gap: 8px;
  }
  .word-meta {
    font-size: 9.5px;
    letter-spacing: 0.16em;
  }
}

@media (prefers-reduced-motion: reduce) {
  *,
  *::before,
  *::after {
    transition-duration: 0.01ms !important;
    transition-delay: 0s !important;
    animation: none !important;
  }
}

.sr-only {
  position: absolute;
  width: 1px;
  height: 1px;
  padding: 0;
  margin: -1px;
  overflow: hidden;
  clip: rect(0, 0, 0, 0);
  white-space: nowrap;
  border: 0;
}
```

## File: `src/lib/sun.ts`

```ts
/** Sunrise / sunset for a place (NOAA-style sunrise equation, good to about a minute). */

const RAD = Math.PI / 180;

export function sunTimes(date: Date, lat: number, lon: number) {
  const jd = date.getTime() / 86400000 + 2440587.5;
  const n = Math.round(jd - 2451545.0 + 0.0008 - lon / 360);
  const jStar = n - lon / 360; // mean solar noon (east longitudes positive)
  const M = (357.5291 + 0.98560028 * jStar) % 360;
  const C = 1.9148 * Math.sin(M * RAD) + 0.02 * Math.sin(2 * M * RAD) + 0.0003 * Math.sin(3 * M * RAD);
  const lambda = (M + C + 180 + 102.9372) % 360;
  const jTransit = 2451545.0 + jStar + 0.0053 * Math.sin(M * RAD) - 0.0069 * Math.sin(2 * lambda * RAD);
  const sinDec = Math.sin(lambda * RAD) * Math.sin(23.4397 * RAD);
  const cosDec = Math.cos(Math.asin(sinDec));
  const cosW = (Math.sin(-0.833 * RAD) - Math.sin(lat * RAD) * sinDec) / (Math.cos(lat * RAD) * cosDec);
  const w = Math.acos(Math.max(-1, Math.min(1, cosW))) / RAD;
  const toDate = (j: number) => new Date((j - 2440587.5) * 86400000);
  return {rise: toDate(jTransit - w / 360), set: toDate(jTransit + w / 360), noon: toDate(jTransit)};
}

export const UDAIPUR = {lat: 24.5854, lon: 73.7125, tz: 'Asia/Kolkata'};

const fmt = new Intl.DateTimeFormat('en-GB', {hour: '2-digit', minute: '2-digit', hour12: false, timeZone: UDAIPUR.tz});
export const clock = (d: Date) => fmt.format(d);

const span = (ms: number) => {
  const m = Math.max(0, Math.round(ms / 60000));
  const h = Math.floor(m / 60);
  return h ? `${h} h ${String(m % 60).padStart(2, '0')} m` : `${m} min`;
};

export type SunState = {time: string; line: string; dayT: number; isDay: boolean};

/** The sentence the nav shows, plus how far the sun is through its arc today (0 rise … 1 set). */
export function sunState(now = new Date()): SunState {
  const {rise, set} = sunTimes(now, UDAIPUR.lat, UDAIPUR.lon);
  const t = now.getTime();
  const golden = set.getTime() - 55 * 60000;
  let line: string;
  if (t < rise.getTime()) line = `Sunrise ${clock(rise)}`;
  else if (t < golden) line = `Golden hour in ${span(golden - t)}`;
  else if (t < set.getTime()) line = `Golden hour · ${span(set.getTime() - t)} of light`;
  else if (t < set.getTime() + 40 * 60000) line = `Saanjh · the sun just set`;
  else {
    const tomorrow = sunTimes(new Date(t + 86400000), UDAIPUR.lat, UDAIPUR.lon);
    line = `Sunrise ${clock(tomorrow.rise)}`;
  }
  const dayT = (t - rise.getTime()) / (set.getTime() - rise.getTime());
  return {time: clock(now), line, dayT: Math.max(0, Math.min(1, dayT)), isDay: dayT > 0 && dayT < 1};
}
```

## File: `src/scene/atlas.ts`

```ts
/** Small code-drawn sprites: a pigeon flap cycle (white, tinted in the shader) and a clay diya. */

export const BIRD_FRAMES = 7; // 0-5 flap cycle, 6 glide
export const BIRD_CELL = {w: 96, h: 64};

export function birdAtlas(): HTMLCanvasElement {
  const {w, h} = BIRD_CELL;
  const c = document.createElement('canvas');
  c.width = w * BIRD_FRAMES;
  c.height = h;
  const g = c.getContext('2d')!;
  g.fillStyle = '#fff';
  const lift = [1, 0.55, -0.05, -0.55, -0.3, 0.45, 0.12];
  lift.forEach((t, k) => {
    g.save();
    g.translate(k * w, 0);
    const cx = w / 2;
    const cy = 34;
    for (const side of [-1, 1]) {
      // wing: shoulder → wrist → tip, back along the trailing edge
      g.beginPath();
      g.moveTo(cx + side * 3, cy - 2);
      g.quadraticCurveTo(cx + side * 20, cy - 9 - 14 * t, cx + side * 40, cy - 3 - 24 * t);
      g.quadraticCurveTo(cx + side * 26, cy - 2 - 9 * t, cx + side * 15, cy + 1 - 3 * t);
      g.quadraticCurveTo(cx + side * 8, cy + 3, cx + side * 3, cy + 2);
      g.closePath();
      g.fill();
    }
    // body + head + tail fan
    g.beginPath();
    g.ellipse(cx, cy, 5.5, 4, 0, 0, Math.PI * 2);
    g.fill();
    g.beginPath();
    g.arc(cx, cy - 4.5, 2.6, 0, Math.PI * 2);
    g.fill();
    g.beginPath();
    g.moveTo(cx - 3, cy + 2);
    g.lineTo(cx - 5, cy + 10);
    g.lineTo(cx + 5, cy + 10);
    g.lineTo(cx + 3, cy + 2);
    g.closePath();
    g.fill();
    g.restore();
  });
  return c;
}

export const DIYA_PX = {w: 128, h: 64, wickX: 64, wickY: 22};

export function diyaAtlas(): HTMLCanvasElement {
  const c = document.createElement('canvas');
  c.width = DIYA_PX.w;
  c.height = DIYA_PX.h;
  const g = c.getContext('2d')!;
  // bowl
  const body = g.createLinearGradient(0, 18, 0, 60);
  body.addColorStop(0, '#d7834b');
  body.addColorStop(0.45, '#b45a2e');
  body.addColorStop(1, '#6d2d17');
  g.fillStyle = body;
  g.beginPath();
  g.moveTo(10, 24);
  g.bezierCurveTo(18, 50, 44, 58, 64, 58);
  g.bezierCurveTo(84, 58, 110, 50, 118, 24);
  g.closePath();
  g.fill();
  // spout pinch on the right
  g.beginPath();
  g.moveTo(104, 22);
  g.quadraticCurveTo(122, 17, 126, 22);
  g.quadraticCurveTo(118, 30, 106, 30);
  g.fill();
  // rim + dark oil
  g.fillStyle = '#3a190d';
  g.beginPath();
  g.ellipse(64, 24, 54, 8, 0, 0, Math.PI * 2);
  g.fill();
  g.fillStyle = 'rgba(255,196,120,0.55)';
  g.beginPath();
  g.ellipse(70, 24, 30, 3, 0, 0, Math.PI * 2);
  g.fill();
  g.strokeStyle = '#efb27a';
  g.lineWidth = 2.2;
  g.beginPath();
  g.ellipse(64, 24, 54, 8, 0, 0.1, Math.PI - 0.1);
  g.stroke();
  // painted dots
  g.fillStyle = '#f6e6c6';
  for (let i = 0; i < 7; i++) {
    const t = i / 6;
    const x = 26 + t * 76;
    const y = 40 + Math.sin(t * Math.PI) * 6;
    g.beginPath();
    g.arc(x, y, 1.8, 0, Math.PI * 2);
    g.fill();
  }
  // wick
  g.strokeStyle = '#2a1408';
  g.lineWidth = 2;
  g.beginPath();
  g.moveTo(62, 25);
  g.lineTo(64, DIYA_PX.wickY);
  g.stroke();
  return c;
}
```

## File: `src/scene/engine.ts`

```ts
import L from './layers.json';
import {BIRD_CELL, BIRD_FRAMES, DIYA_PX, birdAtlas, diyaAtlas} from './atlas';
import {type Prog, loadImage, program, texture} from './gl';
import {FH, HORIZON, type Fit, type Layout, fit, layout, toFrame} from './layout';
import {Ripples} from './ripples';
import * as S from './shaders';
import {type WordTexture, renderWord, resetWordMetrics, wordMetrics} from './word';

/** How far each layer slides for a pointer at the window edge (frame px). */
const PAR = {plate: 4, word: 6, palace: 8, water: 8, birds: 12, steps: 24, boug: 30};

export type LayoutInfo = {
  wordLeft: number;
  wordRight: number;
  wordBaseline: number;
  wordCapTop: number;
  palaceBase: number;
  s: number;
};

export type EngineOptions = {
  calm: boolean;
  onReady?: () => void;
  onLayout?: (info: LayoutInfo) => void;
  onDiyas?: (n: number) => void;
  /** called every frame with the headline's parallax shift in window px */
  onParallax?: (x: number, y: number) => void;
};

type Diya = {x: number; y: number; born: number; seed: number; vx: number; next: number};
type Bract = {x: number; y: number; vx: number; vy: number; rot: number; vr: number; spin: number; vs: number; size: number; landY: number; floating: number; age: number; seed: number};
type Bird = {delay: number; ox: number; oy: number; size: number; rate: number; seed: number};
type Sortie = {start: number; pts: [number, number][]; dur: number};

const clamp = (v: number, a: number, b: number) => Math.min(b, Math.max(a, v));
const ease = (t: number) => 1 - Math.pow(1 - clamp(t, 0, 1), 3);
const easeExpo = (t: number) => (t >= 1 ? 1 : 1 - Math.pow(2, -10 * clamp(t, 0, 1)));
const rand = (a: number, b: number) => a + Math.random() * (b - a);

function catmull(pts: [number, number][], u: number): [number, number] {
  const n = pts.length - 1;
  const x = clamp(u, 0, 1) * n;
  const i = Math.min(n - 1, Math.floor(x));
  const t = x - i;
  const p0 = pts[Math.max(0, i - 1)];
  const p1 = pts[i];
  const p2 = pts[i + 1];
  const p3 = pts[Math.min(n, i + 2)];
  const f = (a: number, b: number, c: number, d: number) =>
    0.5 * (2 * b + (-a + c) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (-a + 3 * b - 3 * c + d) * t * t * t);
  return [f(p0[0], p1[0], p2[0], p3[0]), f(p0[1], p1[1], p2[1], p3[1])];
}

export class Engine {
  readonly canvas: HTMLCanvasElement;
  private gl: WebGL2RenderingContext;
  private opts: EngineOptions;
  private host: HTMLElement;
  private disposed = false;
  private raf = 0;
  private ro: ResizeObserver;

  private quad: WebGLBuffer;
  private vao: WebGLVertexArrayObject;
  private bg: Prog;
  private sprite: Prog;
  private wordP: Prog;
  private flame: Prog;
  private tex: Record<string, WebGLTexture> = {};
  private heightTex: WebGLTexture;
  private wordTex: WebGLTexture | null = null;
  private word: WordTexture | null = null;
  private wordCapPx = 0;

  private dpr = 1;
  private f!: Fit;
  private lay!: Layout;
  private ready = false;
  private t = 0;
  private introAt = -1;
  private last = 0;
  private dtAcc = 0;
  private slowFrames: number[] = [];

  private ptr = {x: 0, y: 0, tx: 0, ty: 0, wx: -1, wy: -1, lastWX: -1, lastWY: -1, inside: false};
  private par = {x: 0, y: 0};
  private gust = {x: 0, y: 0};

  private ripples = new Ripples();
  private boat = {x: 0, wait: 0, wakeTick: 0, inited: false};
  private diyas: Diya[] = [];
  private bracts: Bract[] = [];
  private nextBract = 2.5;
  private birds: Bird[] = [];
  private sortie: Sortie | null = null;
  private nextSortie = 6;
  private nextFish = 3;

  constructor(host: HTMLElement, opts: EngineOptions) {
    this.host = host;
    this.opts = opts;
    const canvas = document.createElement('canvas');
    canvas.className = 'scene-canvas';
    canvas.setAttribute('aria-hidden', 'true');
    host.appendChild(canvas);
    this.canvas = canvas;
    const gl = canvas.getContext('webgl2', {alpha: false, antialias: false, premultipliedAlpha: true, powerPreference: 'high-performance'});
    if (!gl) {
      canvas.remove();
      throw new Error('WebGL2 unavailable');
    }
    this.gl = gl;
    performance.mark('palace:gl-start');
    this.bg = program(gl, S.FULL_VS, S.BG_FS, 'bg');
    this.sprite = program(gl, S.SPRITE_VS, S.SPRITE_FS, 'sprite');
    this.wordP = program(gl, S.SPRITE_VS, S.WORD_FS, 'word');
    this.flame = program(gl, S.SPRITE_VS, S.FLAME_FS, 'flame');
    performance.measure('palace:compile', 'palace:gl-start');

    this.vao = gl.createVertexArray()!;
    gl.bindVertexArray(this.vao);
    this.quad = gl.createBuffer()!;
    gl.bindBuffer(gl.ARRAY_BUFFER, this.quad);
    gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([0, 0, 1, 0, 0, 1, 1, 1]), gl.STATIC_DRAW);
    gl.enableVertexAttribArray(0);
    gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);

    this.heightTex = gl.createTexture()!;
    gl.bindTexture(gl.TEXTURE_2D, this.heightTex);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.R16F, this.ripples.W, this.ripples.H, 0, gl.RED, gl.FLOAT, this.ripples.cur);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);

    for (let i = 0; i < 10; i++) {
      this.birds.push({delay: i * 0.11 + rand(0, 0.08), ox: rand(-1, 1), oy: rand(-1, 1), size: rand(0.82, 1.12), rate: rand(11, 14), seed: Math.random() * 10});
    }

    this.ro = new ResizeObserver(() => this.resize());
    this.ro.observe(host);
    this.resize();
    window.addEventListener('pointermove', this.onMove, {passive: true});
    canvas.addEventListener('pointerdown', this.onDown);
    document.addEventListener('pointerleave', this.onLeave);
    this.load();
  }

  // ── loading ────────────────────────────────────────────────────────────────────────────────
  private async load() {
    const names = ['plate', 'palace', 'boat', 'steps', 'bougainvillea', 'bract'] as const;
    const srcs = {plate: L.plate.src, palace: L.palace.src, boat: L.boat.src, steps: L.steps.src, bougainvillea: L.bougainvillea.src, bract: L.bract.src};
    try {
      const [imgs] = await Promise.all([
        Promise.all(names.map((n) => loadImage(`/img/${srcs[n]}`))),
        document.fonts.load(`520 120px "Bodoni Moda Variable"`).catch(() => null),
      ]);
      if (this.disposed) return;
      resetWordMetrics(); // the first measure may have used a fallback face
      const gl = this.gl;
      names.forEach((n, i) => (this.tex[n] = texture(gl, imgs[i])));
      this.tex.birds = texture(gl, birdAtlas());
      this.tex.diya = texture(gl, diyaAtlas());
      this.resize(true);
      this.ready = true;
      performance.measure('palace:ready', 'palace:gl-start');
      this.last = performance.now();
      this.raf = requestAnimationFrame(this.frame);
    } catch (e) {
      console.error(e);
      this.host.dataset.glFailed = '1';
    }
  }

  // ── sizing ─────────────────────────────────────────────────────────────────────────────────
  private resize(forceWord = false) {
    const W = this.host.clientWidth || window.innerWidth;
    const H = this.host.clientHeight || window.innerHeight;
    if (!W || !H) return;
    this.dpr = Math.min(window.devicePixelRatio || 1, this.dprCap);
    this.canvas.width = Math.round(W * this.dpr);
    this.canvas.height = Math.round(H * this.dpr);
    this.canvas.style.width = `${W}px`;
    this.canvas.style.height = `${H}px`;
    this.f = fit(W, H);
    const navPx = W < 760 ? 64 : 84;
    this.lay = layout(this.f, navPx, wordMetrics().ratio);
    const capPx = Math.round(this.lay.word.capH * this.f.s * this.dpr);
    if (this.ready || forceWord) {
      if (forceWord || !this.word || Math.abs(capPx - this.wordCapPx) / this.wordCapPx > 0.015) this.buildWord(capPx);
    }
    if (!this.boat.inited) {
      this.boat.x = this.f.visL + (this.f.visR - this.f.visL) * 0.1;
      this.boat.inited = true;
    }
    this.emitLayout();
  }
  private dprCap = 1.5;

  private buildWord(capPx: number) {
    const gl = this.gl;
    this.word = renderWord(capPx, this.word?.canvas);
    this.wordCapPx = capPx;
    if (this.wordTex) gl.deleteTexture(this.wordTex);
    this.wordTex = texture(gl, this.word.canvas, false);
    this.emitLayout();
  }

  private wordQuad() {
    const w = this.word!;
    const k = 1 / (this.f.s * this.dpr); // canvas px → frame px
    const qw = w.widthPx * k;
    const qh = w.heightPx * k;
    const x = this.lay.word.cx - qw / 2;
    const y = this.lay.word.capTop - w.capTopPx * k;
    return {x, y, w: qw, h: qh, padX: w.padX * k};
  }

  private emitLayout() {
    if (!this.word || !this.lay) return;
    const q = this.wordQuad();
    const {s, ox, oy} = this.f;
    this.opts.onLayout?.({
      wordLeft: (q.x + q.padX) * s + ox,
      wordRight: (q.x + q.w - q.padX) * s + ox,
      wordBaseline: this.lay.word.baseline * s + oy,
      wordCapTop: this.lay.word.capTop * s + oy,
      palaceBase: this.lay.palace.base * s + oy,
      s,
    });
  }

  // ── input ──────────────────────────────────────────────────────────────────────────────────
  private onMove = (e: PointerEvent) => {
    const r = this.host.getBoundingClientRect();
    const x = e.clientX - r.left;
    const y = e.clientY - r.top;
    this.ptr.inside = y >= 0 && y <= r.height;
    this.ptr.tx = clamp((x / r.width) * 2 - 1, -1, 1);
    this.ptr.ty = clamp((y / r.height) * 2 - 1, -1, 1);
    if (!this.f) return;
    const [fx, fy] = toFrame(this.f, x, y);
    this.ptr.wx = fx;
    this.ptr.wy = fy;
  };

  private onLeave = () => {
    this.ptr.tx = 0;
    this.ptr.ty = 0;
    this.ptr.wx = -1;
  };

  private onDown = (e: PointerEvent) => {
    if (!this.ready || !this.f) return;
    const r = this.host.getBoundingClientRect();
    const [fx, fy] = toFrame(this.f, e.clientX - r.left, e.clientY - r.top);
    const P = this.lay.palace;
    const px = fx - this.par.x * PAR.palace;
    const py = fy - this.par.y * PAR.palace * 0.5;
    if (px > P.x && px < P.x + P.w && py > P.y + P.h * 0.08 && py < P.base) {
      this.startSortie(true);
      return;
    }
    if (fy > HORIZON + 14) this.addDiya(fx - this.par.x * PAR.water, fy - this.par.y * PAR.water * 0.5);
  };

  /** Float a diya somewhere calm in the lake (used by the keyboard-accessible button). */
  floatDiya() {
    if (!this.ready) return;
    const {visL, visR} = this.f;
    const x = rand(visL + (visR - visL) * 0.3, visL + (visR - visL) * 0.62);
    const y = rand(HORIZON + 150, HORIZON + 300);
    this.addDiya(x, y);
  }

  private addDiya(x: number, y: number) {
    if (this.diyas.length >= 14) this.diyas.shift();
    this.diyas.push({x, y, born: this.t, seed: Math.random() * 100, vx: rand(1.6, 3.2) * (Math.random() < 0.8 ? 1 : -1), next: this.t + 0.8});
    const d = Ripples.depth(y);
    this.dropPlate(x, y, PAR.water, 8 + 22 * d, 1.1);
    this.opts.onDiyas?.(this.diyas.length);
  }

  /** inject into the height map at a point given in some layer's space */
  private dropPlate(x: number, y: number, layerPar: number, r: number, amp: number) {
    const dx = this.par.x * (layerPar - PAR.plate);
    const dy = this.par.y * (layerPar - PAR.plate) * 0.5;
    this.ripples.drop(x + dx, y + dy, r, amp);
  }

  private startSortie(now = false) {
    if (this.sortie && this.t - this.sortie.start < this.sortie.dur + 1.5) return;
    const P = this.lay.palace;
    const g = this.lay.g;
    const cx = P.cx;
    const R = P.parapet;
    const dir = Math.random() < 0.5 ? 1 : -1;
    const pts: [number, number][] = [
      [cx + 30 * g * dir, R + 6 * g],
      [cx - 200 * g * dir, R - 110 * g],
      [cx - 470 * g * dir, R - 230 * g],
      [cx - 150 * g * dir, R - 330 * g],
      [cx + 320 * g * dir, R - 290 * g],
      [cx + 560 * g * dir, R - 150 * g],
      [cx + 260 * g * dir, R - 40 * g],
      [cx - 20 * g * dir, R + 4 * g],
    ];
    this.sortie = {start: this.t + (now ? 0 : 0.2), pts, dur: 13};
    this.nextSortie = this.t + rand(24, 36);
  }

  // ── simulation ─────────────────────────────────────────────────────────────────────────────
  private update(dt: number) {
    const calm = this.opts.calm;
    const t = this.t;
    const f = this.f;
    const lay = this.lay;

    // parallax spring
    const k = 1 - Math.exp(-dt * 3.2);
    this.ptr.x += (this.ptr.tx - this.ptr.x) * k;
    this.ptr.y += (this.ptr.ty - this.ptr.y) * k;
    this.par.x = calm ? 0 : -this.ptr.x;
    this.par.y = calm ? 0 : -this.ptr.y;
    this.gust.x *= Math.exp(-dt * 1.6);
    this.gust.y *= Math.exp(-dt * 1.6);
    this.opts.onParallax?.(this.par.x * PAR.word * f.s, this.par.y * PAR.word * 0.5 * f.s);

    // pointer wake on the water, and a rustle when it brushes the bougainvillea
    const {wx, wy} = this.ptr;
    if (wx >= 0 && !calm) {
      const mdx = wx - this.ptr.lastWX;
      const mdy = wy - this.ptr.lastWY;
      const moved = Math.hypot(mdx, mdy);
      if (this.ptr.lastWX >= 0 && moved > 5) {
        if (wy > HORIZON + 6) {
          const d = Ripples.depth(wy);
          this.dropPlate(wx - this.par.x * PAR.water, wy - this.par.y * PAR.water * 0.5, PAR.water, 5 + 14 * d, clamp(moved * 0.012, 0.05, 0.32));
        }
        const B = L.bougainvillea;
        const bx = wx - (B.x - lay.bougShiftX);
        const by = wy - (B.y + lay.bougShiftY);
        if (bx > 0 && by > 0 && bx < B.w * lay.fgScale && by < B.h * lay.fgScale) {
          this.gust.x = clamp(this.gust.x + mdx * 0.06, -3, 3);
          this.gust.y = clamp(this.gust.y + mdy * 0.04, -2, 2);
        }
        this.ptr.lastWX = wx;
        this.ptr.lastWY = wy;
      } else if (this.ptr.lastWX < 0) {
        this.ptr.lastWX = wx;
        this.ptr.lastWY = wy;
      }
    } else this.ptr.lastWX = -1;

    if (calm) return;

    // boat crossing
    const B = lay.boat;
    if (this.boat.wait > 0) {
      this.boat.wait -= dt;
      if (this.boat.wait <= 0) this.boat.x = f.visL - B.w - 30;
    } else {
      this.boat.x += dt * 21 * (0.7 + 0.3 * lay.g);
      if (this.boat.x > f.visR + 30) this.boat.wait = 5;
      if ((this.boat.wakeTick += dt) > 0.05) {
        this.boat.wakeTick = 0;
        const d = Ripples.depth(B.waterline);
        this.dropPlate(this.boat.x + B.w * 0.1, B.waterline + 2, PAR.water, 5 + 8 * d, 0.16);
        this.dropPlate(this.boat.x + B.w * 0.93, B.waterline + 1, PAR.water, 4 + 6 * d, 0.12);
      }
    }

    // a fish rising now and then
    if (t > this.nextFish) {
      this.nextFish = t + rand(2.5, 6);
      const x = rand(f.visL + 60, f.visR - 60);
      const y = rand(HORIZON + 40, FH - 40);
      this.ripples.drop(x, y, 3 + 10 * Ripples.depth(y), 0.35);
    }

    // diyas
    for (const d of this.diyas) {
      d.x += d.vx * dt;
      if (t > d.next) {
        d.next = t + rand(0.9, 1.6);
        this.dropPlate(d.x, d.y, PAR.water, 3 + 8 * Ripples.depth(d.y), 0.06);
      }
    }
    const before = this.diyas.length;
    this.diyas = this.diyas.filter((d) => t - d.born < 78 && d.x > f.visL - 80 && d.x < f.visR + 80);
    if (this.diyas.length !== before) this.opts.onDiyas?.(this.diyas.length);

    // bracts
    if (t > this.nextBract && this.introAt >= 0) {
      this.nextBract = t + rand(1.6, 3.4);
      if (this.bracts.length < 14) this.spawnBract();
    }
    for (const b of this.bracts) {
      b.age += dt;
      if (b.floating < 0) {
        b.vx += (Math.sin(b.age * 1.7 + b.seed) * 16 + this.gust.x * 8 - b.vx) * dt * 1.2;
        b.x += (b.vx - 10) * dt;
        b.y += b.vy * dt;
        b.rot += b.vr * dt;
        b.spin += b.vs * dt;
        if (b.y >= b.landY) {
          b.floating = 0;
          this.dropPlate(b.x, b.y, PAR.water, 6 + 10 * Ripples.depth(b.y), 0.4);
        }
      } else {
        b.floating += dt;
        b.x += 2.4 * dt;
        b.spin += (Math.round(b.spin / Math.PI) * Math.PI - b.spin) * dt * 2;
      }
    }
    this.bracts = this.bracts.filter((b) => b.floating < 16 && b.x > f.visL - 100);

    if (t > this.nextSortie && this.introAt >= 0) this.startSortie();
  }

  private spawnBract() {
    const B = L.bougainvillea;
    const lay = this.lay;
    const sp = B.spawn[Math.floor(Math.random() * B.spawn.length)];
    const s = lay.fgScale;
    const x = B.x + (sp[0] - B.w) * s + B.w - lay.bougShiftX; // scaled about the top-right corner
    const y = B.y + sp[1] * s + lay.bougShiftY;
    if (x < this.f.visL + 20 || x > this.f.visR - 10) return;
    const landY = Math.max(y + 180, rand(FH * 0.84, FH * 0.97));
    this.bracts.push({x, y, vx: 0, vy: rand(24, 38), rot: rand(-1, 1), vr: rand(-1.4, 1.4), spin: rand(0, 6), vs: rand(1.5, 3.2), size: rand(0.7, 1.05) * s, landY, floating: -1, age: 0, seed: Math.random() * 10});
  }

  // ── drawing ────────────────────────────────────────────────────────────────────────────────
  private spriteCommon(p: Prog) {
    const gl = this.gl;
    gl.useProgram(p.p);
    gl.uniform2f(p.u('uRes'), this.f.W, this.f.H);
    gl.uniform3f(p.u('uFit'), this.f.s, this.f.ox, this.f.oy);
  }

  private drawSprite(
    tex: WebGLTexture,
    o: {
      cx: number; cy: number; w: number; h: number; ax?: number; ay?: number; rot?: number; par: number;
      uv?: [number, number, number, number]; alpha?: number; sat?: number; bright?: number; haze?: [number, number, number, number];
      tint?: [number, number, number]; tintAmt?: number; clipY?: number; flip?: boolean; wind?: number; windAnchor?: [number, number]; texPx?: [number, number];
    },
  ) {
    const gl = this.gl;
    const p = this.sprite;
    gl.bindTexture(gl.TEXTURE_2D, tex);
    gl.uniform2f(p.u('uCenter'), o.cx, o.cy);
    gl.uniform2f(p.u('uSize'), o.w, o.h);
    gl.uniform2f(p.u('uAnchor'), o.ax ?? 0, o.ay ?? 0);
    gl.uniform1f(p.u('uRot'), o.rot ?? 0);
    gl.uniform2f(p.u('uPar'), this.par.x * o.par, this.par.y * o.par * 0.5);
    gl.uniform4fv(p.u('uUV'), o.uv ?? [0, 0, 1, 1]);
    gl.uniform1f(p.u('uAlpha'), o.alpha ?? 1);
    gl.uniform1f(p.u('uSat'), o.sat ?? 1);
    gl.uniform1f(p.u('uBright'), o.bright ?? 1);
    gl.uniform4fv(p.u('uHaze'), o.haze ?? [0, 0, 0, 0]);
    gl.uniform3fv(p.u('uTint'), o.tint ?? [1, 1, 1]);
    gl.uniform1f(p.u('uTintAmt'), o.tintAmt ?? 0);
    gl.uniform1f(p.u('uClipY'), o.clipY ?? 1e5);
    gl.uniform1f(p.u('uFlipX'), o.flip ? 1 : 0);
    gl.uniform1f(p.u('uWind'), o.wind ?? 0);
    gl.uniform2fv(p.u('uWindAnchor'), o.windAnchor ?? [0, 0]);
    gl.uniform2fv(p.u('uTexPx'), o.texPx ?? [1, 1]);
    gl.uniform1f(p.u('uTime'), this.t);
    gl.uniform2f(p.u('uGust'), this.gust.x, this.gust.y);
    gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
  }

  private frame = (now: number) => {
    if (this.disposed) return;
    this.raf = requestAnimationFrame(this.frame);
    const dt = Math.min(0.05, (now - this.last) / 1000);
    this.last = now;
    if (this.introAt < 0) {
      this.introAt = this.t;
      this.opts.onReady?.();
    }
    this.t += this.opts.calm ? 0 : dt;
    this.update(dt);
    // fixed-rate ripple sim
    if (!this.opts.calm) {
      this.dtAcc = Math.min(this.dtAcc + dt, 0.05);
      while (this.dtAcc >= 1 / 60) {
        this.ripples.step();
        this.dtAcc -= 1 / 60;
      }
    }
    this.draw();
    this.adaptDpr(dt);
  };

  private adaptDpr(dt: number) {
    if (this.t < 2.5 || this.dprCap <= 1) return;
    this.slowFrames.push(dt);
    if (this.slowFrames.length < 120) return;
    const avg = this.slowFrames.reduce((a, b) => a + b, 0) / this.slowFrames.length;
    this.slowFrames = [];
    if (avg > 0.024 && this.dpr > 1) {
      this.dprCap = Math.max(1, this.dpr * 0.8);
      this.resize();
    }
  }

  private draw() {
    const gl = this.gl;
    const {f, lay, t} = this;
    const intro = this.opts.calm ? 1 : ease((t - this.introAt) / 1.1);
    gl.viewport(0, 0, this.canvas.width, this.canvas.height);
    gl.disable(gl.DEPTH_TEST);
    gl.bindVertexArray(this.vao);

    // upload the height map
    gl.activeTexture(gl.TEXTURE1);
    gl.bindTexture(gl.TEXTURE_2D, this.heightTex);
    gl.texSubImage2D(gl.TEXTURE_2D, 0, 0, 0, this.ripples.W, this.ripples.H, gl.RED, gl.FLOAT, this.ripples.cur);

    const P = lay.palace;
    const pd = {x: this.par.x * (PAR.palace - PAR.plate), y: this.par.y * (PAR.palace - PAR.plate) * 0.5};
    const wd = {x: this.par.x * (PAR.water - PAR.plate), y: this.par.y * (PAR.water - PAR.plate) * 0.5};
    const boatBob = Math.sin(t * 1.1) * 1.0;
    const boatRot = Math.sin(t * 0.9 + 1) * 0.006;
    const Bt = lay.boat;
    const boatTop = Bt.waterline - L.boat.waterline * Bt.k;
    const boatOn = this.boat.wait <= 0;
    const palaceHaze: [number, number, number, number] = [0.93, 0.74, 0.68, 0.1];

    // ── 1. sky + lake ──
    const bg = this.bg;
    gl.disable(gl.BLEND);
    gl.useProgram(bg.p);
    gl.uniform1i(bg.u('uPlate'), 0);
    gl.uniform1i(bg.u('uHeight'), 1);
    gl.uniform1i(bg.u('uPalace'), 2);
    gl.uniform1i(bg.u('uBoat'), 3);
    gl.activeTexture(gl.TEXTURE0);
    gl.bindTexture(gl.TEXTURE_2D, this.tex.plate);
    gl.activeTexture(gl.TEXTURE2);
    gl.bindTexture(gl.TEXTURE_2D, this.tex.palace);
    gl.activeTexture(gl.TEXTURE3);
    gl.bindTexture(gl.TEXTURE_2D, this.tex.boat);
    gl.uniform2f(bg.u('uRes'), f.W, f.H);
    gl.uniform1f(bg.u('uDpr'), this.canvas.width / f.W);
    gl.uniform3f(bg.u('uFit'), f.s, f.ox, f.oy);
    gl.uniform2f(bg.u('uPar'), this.par.x * PAR.plate, this.par.y * PAR.plate * 0.5);
    gl.uniform1f(bg.u('uHorizon'), HORIZON);
    gl.uniform1f(bg.u('uTime'), t);
    gl.uniform1f(bg.u('uIntro'), intro);
    gl.uniform4f(bg.u('uPalRect'), P.x + pd.x, P.y + pd.y, P.w, P.h);
    gl.uniform1f(bg.u('uPalBase'), P.base + pd.y);
    gl.uniform4fv(bg.u('uPalGrade'), palaceHaze);
    gl.uniform4f(bg.u('uBoatRect'), this.boat.x + wd.x, boatTop + boatBob + wd.y, Bt.w, Bt.h);
    gl.uniform1f(bg.u('uBoatLine'), Bt.waterline + boatBob + wd.y);
    gl.uniform1f(bg.u('uBoatOn'), boatOn ? 1 : 0);
    const dArr = new Float32Array(64);
    const diyaFade = (d: Diya) => clamp((t - d.born) / 0.5, 0, 1) * (1 - clamp((t - d.born - 74) / 4, 0, 1));
    this.diyas.forEach((d, i) => {
      const size = this.diyaSize(d.y);
      const flick = 0.82 + 0.18 * Math.sin(t * 11 + d.seed) * Math.sin(t * 7.3 + d.seed * 2);
      dArr.set([d.x + wd.x, d.y + this.diyaBob(d) + wd.y, size, diyaFade(d) * flick], i * 4);
    });
    gl.uniform4fv(bg.u('uDiya'), dArr);
    gl.uniform1i(bg.u('uDiyaN'), this.diyas.length);
    gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);

    // ── 2. headline (behind the palace) ──
    gl.enable(gl.BLEND);
    gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
    gl.activeTexture(gl.TEXTURE0);
    if (this.word && this.wordTex) {
      const q = this.wordQuad();
      const wp = this.wordP;
      this.spriteCommon(wp);
      gl.uniform1i(wp.u('uTex'), 0);
      gl.bindTexture(gl.TEXTURE_2D, this.wordTex);
      gl.uniform2f(wp.u('uCenter'), q.x, q.y);
      gl.uniform2f(wp.u('uSize'), q.w, q.h);
      gl.uniform2f(wp.u('uAnchor'), 0, 0);
      gl.uniform1f(wp.u('uRot'), 0);
      const py = this.par.y * PAR.word * 0.5;
      gl.uniform2f(wp.u('uPar'), this.par.x * PAR.word, py);
      gl.uniform1fv(wp.u('uEdges'), this.word.edges);
      const rise = new Float32Array(7);
      for (let i = 0; i < 7; i++) rise[i] = this.opts.calm ? 1 : easeExpo((t - this.introAt - 0.35 - i * 0.075) / 1.25);
      gl.uniform1fv(wp.u('uRise'), rise);
      gl.uniform1f(wp.u('uClipY'), lay.word.clip + py);
      gl.uniform1f(wp.u('uAlpha'), 0.95 * intro);
      gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
    }

    // ── 3. palace ──
    this.spriteCommon(this.sprite);
    gl.uniform1i(this.sprite.u('uTex'), 0);
    this.drawSprite(this.tex.palace, {cx: P.x, cy: P.y, w: P.w, h: P.h, par: PAR.palace, haze: palaceHaze, sat: 0.9, bright: 0.99, alpha: intro});

    // ── 4. things on the water, far to near: boat and diyas ──
    type Item = {y: number; draw: () => void};
    const items: Item[] = [];
    if (boatOn) {
      items.push({
        y: Bt.waterline,
        draw: () =>
          this.drawSprite(this.tex.boat, {
            cx: this.boat.x + Bt.w / 2, cy: Bt.waterline + boatBob, w: Bt.w, h: Bt.h, ax: 0.5, ay: L.boat.waterline / L.boat.h,
            rot: boatRot, par: PAR.water, haze: [0.93, 0.76, 0.7, 0.06], sat: 0.92, clipY: Bt.waterline + boatBob + 1.5, alpha: intro,
          }),
      });
    }
    for (const d of this.diyas) {
      items.push({y: d.y, draw: () => this.drawDiya(d, diyaFade(d))});
    }
    for (const b of this.bracts) {
      if (b.floating >= 0) items.push({y: b.y, draw: () => this.drawBract(b)});
    }
    items.sort((a, b) => a.y - b.y).forEach((it) => it.draw());

    // ── 5. pigeons ──
    this.drawBirds(intro);

    // ── 6. foreground: steps + woman, bougainvillea, falling bracts ──
    const St = L.steps;
    const fs = lay.fgScale;
    this.drawSprite(this.tex.steps, {cx: St.x * fs, cy: FH, w: St.w * fs, h: St.h * fs, ax: 0, ay: 1, par: PAR.steps, alpha: intro, sat: 0.96});
    const Bg = L.bougainvillea;
    this.drawSprite(this.tex.bougainvillea, {
      cx: Bg.x + Bg.w - lay.bougShiftX, cy: Bg.y + lay.bougShiftY, w: Bg.w * fs, h: Bg.h * fs, ax: 1, ay: 0, par: PAR.boug, alpha: intro,
      wind: this.opts.calm ? 0 : 3.2, windAnchor: Bg.anchor as [number, number], texPx: [Bg.w, Bg.h],
    });
    for (const b of this.bracts) if (b.floating < 0) this.drawBract(b);
  }

  private diyaSize(y: number) {
    const d = Ripples.depth(y);
    return 9 + 34 * Math.pow(d, 1.15);
  }
  private diyaBob(d: Diya) {
    return Math.sin(this.t * 1.6 + d.seed) * 0.6 * (0.3 + Ripples.depth(d.y));
  }

  private drawDiya(d: Diya, a: number) {
    const gl = this.gl;
    const size = this.diyaSize(d.y);
    const y = d.y + this.diyaBob(d);
    const h = size * (DIYA_PX.h / DIYA_PX.w);
    const ay = 0.72;
    this.drawSprite(this.tex.diya, {cx: d.x, cy: y, w: size, h, ax: 0.5, ay, par: PAR.water, alpha: a, clipY: y + h * 0.08, bright: 0.95});
    // flame (additive)
    const fp = this.flame;
    gl.useProgram(fp.p);
    gl.uniform2f(fp.u('uRes'), this.f.W, this.f.H);
    gl.uniform3f(fp.u('uFit'), this.f.s, this.f.ox, this.f.oy);
    const wickY = y + (DIYA_PX.wickY / DIYA_PX.h - ay) * h;
    const fw = size * 0.5;
    gl.uniform2f(fp.u('uCenter'), d.x, wickY + fw * 0.1);
    gl.uniform2f(fp.u('uSize'), fw, fw * 1.5);
    gl.uniform2f(fp.u('uAnchor'), 0.5, 0.85);
    gl.uniform1f(fp.u('uRot'), 0);
    gl.uniform2f(fp.u('uPar'), this.par.x * PAR.water, this.par.y * PAR.water * 0.5);
    gl.uniform1f(fp.u('uFlick'), 0.85 + 0.15 * Math.sin(this.t * 13 + d.seed));
    gl.uniform1f(fp.u('uAlpha'), a);
    gl.uniform1f(fp.u('uTime'), this.t);
    gl.uniform1f(fp.u('uSeed'), d.seed);
    gl.blendFunc(gl.ONE, gl.ONE);
    gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
    gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
    this.spriteCommon(this.sprite);
  }

  private drawBract(b: Bract) {
    const Br = L.bract;
    const tumble = Math.cos(b.spin);
    const par = b.floating < 0 ? PAR.boug : PAR.boug + (PAR.water - PAR.boug) * clamp(b.floating / 0.8, 0, 1);
    const fade = b.floating < 0 ? clamp(b.age / 0.6, 0, 1) : 1 - clamp((b.floating - 11) / 5, 0, 1);
    const bob = b.floating >= 0 ? Math.sin(this.t * 1.7 + b.seed) * 0.8 : 0;
    this.drawSprite(this.tex.bract, {
      cx: b.x, cy: b.y + bob, w: Br.w * b.size * Math.max(0.18, Math.abs(tumble)), h: Br.h * b.size, ax: 0.5, ay: 0.5,
      rot: b.floating < 0 ? b.rot : b.rot * 0.3, par, flip: tumble < 0, alpha: fade, bright: tumble < 0 ? 0.82 : 1,
      clipY: b.floating >= 0 ? b.y + bob + Br.h * b.size * 0.18 : undefined,
    });
  }

  private drawBirds(intro: number) {
    const s = this.sortie;
    if (!s) return;
    const lt = this.t - s.start;
    if (lt < 0) return;
    if (lt > s.dur + 2) {
      this.sortie = null;
      return;
    }
    const g = this.lay.g;
    const cellU = 1 / BIRD_FRAMES;
    for (const b of this.birds) {
      const u = (lt - b.delay) / s.dur;
      if (u <= 0 || u >= 1) continue;
      const spread = Math.pow(Math.sin(Math.PI * u), 0.8);
      const [x, y] = catmull(s.pts, u);
      const [x2, y2] = catmull(s.pts, u + 0.004);
      const vx = x2 - x;
      const vy = y2 - y;
      const px = x + b.ox * 46 * g * spread + Math.sin(lt * 1.3 + b.seed) * 6 * g * spread;
      const py = y + b.oy * 30 * g * spread + Math.cos(lt * 1.1 + b.seed) * 4 * g * spread;
      const climbing = vy < -0.15;
      const flapping = climbing || u < 0.12 || ((lt * 0.45 + b.seed) % 1) < 0.4;
      const frame = flapping ? Math.floor(lt * b.rate + b.seed * 6) % 6 : 6;
      const alpha = clamp(u / 0.03, 0, 1) * (1 - clamp((u - 0.965) / 0.035, 0, 1)) * intro;
      const w = 30 * g * b.size * (0.75 + 0.25 * spread);
      const rot = clamp(Math.atan2(vy, Math.abs(vx) + 1e-3) * 0.5, -0.4, 0.4) * Math.sign(vx || 1);
      this.drawSprite(this.tex.birds, {
        cx: px, cy: py, w, h: (w * BIRD_CELL.h) / BIRD_CELL.w, ax: 0.5, ay: 0.53, rot, par: PAR.birds,
        uv: [frame * cellU, 0, cellU, 1], tint: [0.26, 0.21, 0.27], tintAmt: 1, alpha: alpha * 0.92,
      });
    }
  }

  dispose() {
    this.disposed = true;
    cancelAnimationFrame(this.raf);
    this.ro.disconnect();
    window.removeEventListener('pointermove', this.onMove);
    this.canvas.removeEventListener('pointerdown', this.onDown);
    document.removeEventListener('pointerleave', this.onLeave);
    this.gl.getExtension('WEBGL_lose_context')?.loseContext();
    this.canvas.remove();
  }
}

```

## File: `src/scene/Fallback.tsx`

```tsx
import {useEffect, useState} from 'react';
import L from './layers.json';
import {FH, fit, layout} from './layout';

/** No WebGL2: the same composition as still images (plate, word, palace, foreground). */
export function Fallback() {
  const [size, setSize] = useState({W: window.innerWidth, H: window.innerHeight});
  useEffect(() => {
    const on = () => setSize({W: window.innerWidth, H: window.innerHeight});
    window.addEventListener('resize', on);
    return () => window.removeEventListener('resize', on);
  }, []);
  const f = fit(size.W, size.H);
  const lay = layout(f, size.W < 760 ? 64 : 84, 6.4);
  const P = lay.palace;
  const box = (x: number, y: number, w: number, h: number) => ({left: x * f.s + f.ox, top: y * f.s + f.oy, width: w * f.s, height: h * f.s});
  const fs = lay.fgScale;
  const B = L.bougainvillea;
  const St = L.steps;
  return (
    <div className="fallback" aria-hidden="true">
      <img src={`/img/${L.plate.src}`} alt="" style={box(0, 0, 1536, 1024)} />
      <span className="fallback-word" style={{left: lay.word.cx * f.s + f.ox, top: lay.word.capTop * f.s + f.oy, fontSize: lay.word.capH * f.s * 1.45}}>
        UDAIPUR
      </span>
      <img src={`/img/${L.palace.src}`} alt="" style={box(P.x, P.y, P.w, P.h)} />
      <img src={`/img/${St.src}`} alt="" style={box(0, FH - St.h * fs, St.w * fs, St.h * fs)} />
      <img src={`/img/${B.src}`} alt="" style={box(B.x + B.w - lay.bougShiftX - B.w * fs, B.y + lay.bougShiftY, B.w * fs, B.h * fs)} />
    </div>
  );
}
```

## File: `src/scene/gl.ts`

```ts
export type Prog = {
  p: WebGLProgram;
  u: (name: string) => WebGLUniformLocation | null;
};

function shader(gl: WebGL2RenderingContext, type: number, src: string) {
  const s = gl.createShader(type)!;
  gl.shaderSource(s, src);
  gl.compileShader(s);
  return s;
}

/** Compile + link; reads the status only after linking, so the driver can work in parallel. */
export function program(gl: WebGL2RenderingContext, vs: string, fs: string, label: string): Prog {
  const p = gl.createProgram()!;
  const v = shader(gl, gl.VERTEX_SHADER, vs);
  const f = shader(gl, gl.FRAGMENT_SHADER, fs);
  gl.attachShader(p, v);
  gl.attachShader(p, f);
  gl.bindAttribLocation(p, 0, 'aPos');
  gl.linkProgram(p);
  if (!gl.getProgramParameter(p, gl.LINK_STATUS)) {
    const msg = `${label}: ${gl.getProgramInfoLog(p)} ${gl.getShaderInfoLog(v)} ${gl.getShaderInfoLog(f)}`;
    throw new Error(msg);
  }
  gl.deleteShader(v);
  gl.deleteShader(f);
  const cache = new Map<string, WebGLUniformLocation | null>();
  return {
    p,
    u: (name) => {
      if (!cache.has(name)) cache.set(name, gl.getUniformLocation(p, name));
      return cache.get(name)!;
    },
  };
}

export function texture(gl: WebGL2RenderingContext, src: TexImageSource, mips = true) {
  const t = gl.createTexture()!;
  gl.bindTexture(gl.TEXTURE_2D, t);
  gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, true);
  gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, src);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
  if (mips) {
    gl.generateMipmap(gl.TEXTURE_2D);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR);
  } else {
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR);
  }
  return t;
}

export async function loadImage(url: string) {
  const img = new Image();
  img.decoding = 'async';
  img.src = url;
  await img.decode();
  return img;
}
```

## File: `src/scene/layers.json`

```json
{
 "frame": {
  "w": 1536,
  "h": 1024
 },
 "plate": {
  "src": "sky-lake.webp",
  "horizon": 617
 },
 "palace": {
  "src": "palace.webp",
  "x": 18,
  "y": 65,
  "w": 1502,
  "h": 846,
  "base": 842,
  "parapet": 319,
  "domeTop": 80,
  "finial": 3
 },
 "boat": {
  "src": "boat.webp",
  "x": 18,
  "y": 142,
  "w": 1503,
  "h": 744,
  "waterline": 741
 },
 "bougainvillea": {
  "src": "bougainvillea.webp",
  "x": 658,
  "y": -28,
  "w": 906,
  "h": 567,
  "spawn": [
   [
    431,
    103
   ],
   [
    862,
    114
   ],
   [
    440,
    129
   ],
   [
    287,
    135
   ],
   [
    360,
    130
   ],
   [
    286,
    146
   ],
   [
    692,
    227
   ],
   [
    867,
    416
   ],
   [
    772,
    178
   ],
   [
    380,
    177
   ],
   [
    823,
    107
   ],
   [
    358,
    161
   ],
   [
    800,
    392
   ],
   [
    862,
    118
   ],
   [
    831,
    449
   ],
   [
    477,
    69
   ],
   [
    783,
    403
   ],
   [
    360,
    194
   ],
   [
    806,
    403
   ],
   [
    432,
    38
   ],
   [
    865,
    198
   ],
   [
    810,
    108
   ],
   [
    60,
    74
   ],
   [
    71,
    61
   ],
   [
    764,
    70
   ],
   [
    867,
    239
   ],
   [
    458,
    133
   ],
   [
    270,
    167
   ],
   [
    671,
    39
   ],
   [
    390,
    76
   ],
   [
    834,
    202
   ],
   [
    69,
    88
   ],
   [
    669,
    279
   ],
   [
    818,
    117
   ],
   [
    324,
    233
   ],
   [
    650,
    273
   ],
   [
    678,
    272
   ],
   [
    395,
    166
   ],
   [
    318,
    253
   ],
   [
    778,
    410
   ],
   [
    271,
    193
   ],
   [
    441,
    130
   ],
   [
    353,
    121
   ],
   [
    861,
    191
   ],
   [
    666,
    254
   ],
   [
    493,
    135
   ],
   [
    664,
    244
   ],
   [
    456,
    85
   ],
   [
    422,
    40
   ],
   [
    691,
    53
   ],
   [
    840,
    114
   ],
   [
    55,
    76
   ],
   [
    259,
    177
   ],
   [
    660,
    254
   ],
   [
    800,
    170
   ],
   [
    549,
    52
   ],
   [
    840,
    115
   ],
   [
    800,
    167
   ],
   [
    295,
    141
   ],
   [
    506,
    169
   ],
   [
    777,
    186
   ],
   [
    830,
    432
   ],
   [
    431,
    61
   ],
   [
    693,
    89
   ],
   [
    359,
    130
   ],
   [
    430,
    57
   ],
   [
    696,
    221
   ],
   [
    695,
    73
   ],
   [
    767,
    275
   ],
   [
    427,
    32
   ],
   [
    417,
    142
   ],
   [
    855,
    421
   ],
   [
    846,
    429
   ],
   [
    295,
    196
   ],
   [
    281,
    141
   ],
   [
    35,
    81
   ],
   [
    320,
    248
   ],
   [
    782,
    257
   ],
   [
    478,
    129
   ],
   [
    515,
    80
   ],
   [
    364,
    210
   ],
   [
    264,
    156
   ],
   [
    366,
    190
   ],
   [
    764,
    61
   ],
   [
    72,
    63
   ],
   [
    466,
    29
   ],
   [
    435,
    144
   ],
   [
    367,
    159
   ],
   [
    867,
    418
   ],
   [
    284,
    158
   ],
   [
    504,
    69
   ],
   [
    780,
    186
   ],
   [
    720,
    98
   ],
   [
    49,
    89
   ],
   [
    322,
    144
   ],
   [
    838,
    123
   ],
   [
    444,
    121
   ],
   [
    472,
    68
   ],
   [
    402,
    49
   ],
   [
    496,
    155
   ],
   [
    348,
    239
   ],
   [
    675,
    254
   ],
   [
    551,
    54
   ],
   [
    767,
    266
   ],
   [
    394,
    103
   ],
   [
    367,
    213
   ],
   [
    819,
    93
   ],
   [
    351,
    247
   ],
   [
    712,
    208
   ],
   [
    513,
    82
   ],
   [
    299,
    137
   ],
   [
    477,
    67
   ],
   [
    499,
    173
   ],
   [
    859,
    403
   ],
   [
    374,
    218
   ],
   [
    679,
    245
   ],
   [
    432,
    30
   ],
   [
    452,
    114
   ],
   [
    763,
    171
   ],
   [
    351,
    160
   ],
   [
    357,
    168
   ],
   [
    855,
    399
   ],
   [
    344,
    151
   ],
   [
    410,
    43
   ],
   [
    357,
    159
   ],
   [
    483,
    43
   ],
   [
    477,
    57
   ],
   [
    275,
    153
   ],
   [
    304,
    144
   ],
   [
    80,
    74
   ],
   [
    786,
    382
   ],
   [
    658,
    270
   ],
   [
    426,
    122
   ],
   [
    806,
    405
   ],
   [
    699,
    242
   ],
   [
    428,
    50
   ],
   [
    466,
    93
   ],
   [
    275,
    165
   ],
   [
    374,
    185
   ],
   [
    351,
    138
   ],
   [
    438,
    111
   ],
   [
    397,
    79
   ],
   [
    446,
    59
   ],
   [
    513,
    154
   ],
   [
    395,
    114
   ],
   [
    453,
    133
   ],
   [
    784,
    380
   ],
   [
    484,
    42
   ],
   [
    317,
    146
   ],
   [
    779,
    178
   ],
   [
    790,
    373
   ],
   [
    450,
    31
   ],
   [
    318,
    151
   ],
   [
    675,
    288
   ],
   [
    389,
    60
   ],
   [
    692,
    243
   ],
   [
    265,
    165
   ],
   [
    693,
    234
   ],
   [
    777,
    386
   ],
   [
    438,
    50
   ],
   [
    520,
    133
   ],
   [
    494,
    49
   ],
   [
    432,
    41
   ],
   [
    387,
    79
   ],
   [
    350,
    140
   ],
   [
    333,
    163
   ],
   [
    423,
    160
   ],
   [
    62,
    93
   ],
   [
    859,
    396
   ],
   [
    773,
    28
   ],
   [
    680,
    297
   ],
   [
    865,
    400
   ],
   [
    383,
    80
   ],
   [
    672,
    41
   ],
   [
    818,
    85
   ],
   [
    653,
    267
   ],
   [
    781,
    284
   ],
   [
    297,
    162
   ],
   [
    682,
    248
   ],
   [
    518,
    157
   ]
  ],
  "anchor": [
   0.9690949227373068,
   0.04938271604938271
  ]
 },
 "steps": {
  "src": "steps.webp",
  "x": 0,
  "y": 525,
  "w": 711,
  "h": 499
 },
 "bract": {
  "src": "bract.webp",
  "x": 1350,
  "y": 398,
  "w": 53,
  "h": 60
 }
}
```

## File: `src/scene/layout.ts`

```ts
import L from './layers.json';

/** Every layer lives in the 1536×1024 space the paintings share ("frame px"). */
export const FW = L.frame.w;
export const FH = L.frame.h;
export const HORIZON = L.plate.horizon;

/** Palace design placement at group scale 1 (frame px). */
const PAL_W = 840;
const PAL_CX = 768;
export const PAL_BASE = 700; // plinth line on the water, 83 px below the shoreline
/** Letter cap height at group scale 1, and how much of it the central dome overlaps (from the baseline up). */
const CAP_H = 175;
const OVER = 0.36;
/** The boat's lane: nearer than the palace, so a little larger than true scale would make it. */
const BOAT_LINE = 750;
const BOAT_W = 210;

export type Fit = {
  W: number;
  H: number;
  s: number;
  ox: number;
  oy: number;
  /** visible frame rectangle */
  visL: number;
  visR: number;
  visT: number;
};

/** Cover the window, centred, pinned to the bottom: wide windows lose only empty sky at the top. */
export function fit(W: number, H: number): Fit {
  const s = Math.max(W / FW, H / FH);
  const ox = (W - FW * s) / 2;
  const oy = H - FH * s;
  return {W, H, s, ox, oy, visL: -ox / s, visR: (W - ox) / s, visT: -oy / s};
}

export type Rect = {x: number; y: number; w: number; h: number};

export type Layout = {
  fit: Fit;
  g: number;
  palace: Rect & {base: number; parapet: number; cx: number};
  /** cap box of the word (frame px); the texture quad is padded around it. Letters rise out of `clip`. */
  word: {capTop: number; capH: number; baseline: number; clip: number; cx: number; maxW: number};
  boat: {w: number; h: number; waterline: number; k: number};
  fgScale: number;
  bougShiftY: number;
  bougShiftX: number;
};

/**
 * Size the palace + headline group so the letters never run under the nav, and shrink it on wide or
 * narrow windows. The domes always overlap the lower third of the letters (so the word stays readable)
 * and the letters rise from behind the roof parapet.
 * @param navPx height the nav needs in window px
 * @param wordRatio word width / cap height for the loaded display face
 */
export function layout(f: Fit, navPx: number, wordRatio: number): Layout {
  const P = L.palace;
  const k1 = PAL_W / P.w; // texture px → frame px at g = 1
  const visW = f.visR - f.visL;
  const availTop = f.visT + (navPx + 20) / f.s;
  // capTop(g) = BASE − (palace base→dome top + (1 − OVER)·CAP_H)·g
  const span = (P.base - P.domeTop) * k1 + (1 - OVER) * CAP_H;
  let g = Math.min(1.08, (PAL_BASE - availTop) / span, (0.96 * visW) / PAL_W);
  g = Math.max(0.36, g);
  const k = k1 * g;
  const pw = P.w * k;
  const ph = P.h * k;
  const cx = Math.min(Math.max(PAL_CX, f.visL + pw / 2 + 8), f.visR - pw / 2 - 8);
  const palace = {x: cx - pw / 2, y: PAL_BASE - P.base * k, w: pw, h: ph, base: PAL_BASE, parapet: PAL_BASE - (P.base - P.parapet) * k, cx};

  // Word: as large as the group allows, but never wider than ~92% of what is visible
  const capByWidth = (0.92 * visW) / wordRatio;
  const capH = Math.min(CAP_H * g, capByWidth);
  const domeTop = PAL_BASE - (P.base - P.domeTop) * k;
  const baseline = domeTop + OVER * capH;
  const word = {capTop: baseline - capH, capH, baseline, clip: palace.parapet, cx: (f.visL + f.visR) / 2, maxW: 0.92 * visW};

  const bw = BOAT_W * (0.62 + 0.38 * g);
  const kb = bw / L.boat.w;
  const boat = {w: bw, h: L.boat.h * kb, waterline: BOAT_LINE, k: kb};

  const fgScale = Math.max(0.5, Math.min(1, Math.sqrt(visW / FW)));
  const bougShiftY = Math.max(0, Math.min(140, f.visT - 150));
  const bougShiftX = Math.max(0, FW - f.visR) * 0.85;
  return {fit: f, g, palace, word, boat, fgScale, bougShiftY, bougShiftX};
}

/** frame px → window px */
export const toWin = (f: Fit, x: number, y: number) => [x * f.s + f.ox, y * f.s + f.oy] as const;
/** window px → frame px */
export const toFrame = (f: Fit, x: number, y: number) => [(x - f.ox) / f.s, (y - f.oy) / f.s] as const;
```

## File: `src/scene/ripples.ts`

```ts
import {FH, FW, HORIZON} from './layout';

/**
 * A damped 2-D wave equation over the lake, run on the CPU (35k cells) and uploaded as an R16F height map.
 * The water is laid out in screen space but faked into perspective:
 * - cells are twice as wide as they are tall, so rings read as ellipses;
 * - the wave speed falls toward the horizon, so far rings are smaller and slower.
 */
export class Ripples {
  readonly W = 256;
  readonly H = 136;
  cur: Float32Array;
  prev: Float32Array;
  private c2: Float32Array;
  private damp: Float32Array;

  constructor() {
    const n = this.W * this.H;
    this.cur = new Float32Array(n);
    this.prev = new Float32Array(n);
    this.c2 = new Float32Array(this.H);
    this.damp = new Float32Array(this.H);
    for (let j = 0; j < this.H; j++) {
      const d = j / (this.H - 1);
      this.c2[j] = 0.07 + 0.4 * d;
      this.damp[j] = 0.975 + 0.017 * d;
    }
  }

  /** depth 0 at the shoreline … 1 at the bottom edge of the frame */
  static depth(fy: number) {
    return Math.min(1, Math.max(0, (fy - HORIZON) / (FH - HORIZON)));
  }

  /** Push the surface down in a soft disc. r is in frame px at that depth. */
  drop(fx: number, fy: number, r: number, amp: number) {
    const {W, H} = this;
    const gx = (fx / FW) * W;
    const gy = Ripples.depth(fy) * (H - 1);
    const rx = Math.max(0.8, (r / FW) * W);
    const ry = Math.max(0.8, rx * 0.9);
    const x0 = Math.max(1, Math.floor(gx - rx * 2));
    const x1 = Math.min(W - 2, Math.ceil(gx + rx * 2));
    const y0 = Math.max(1, Math.floor(gy - ry * 2));
    const y1 = Math.min(H - 2, Math.ceil(gy + ry * 2));
    for (let j = y0; j <= y1; j++) {
      for (let i = x0; i <= x1; i++) {
        const dx = (i - gx) / rx;
        const dy = (j - gy) / ry;
        const q = dx * dx + dy * dy;
        if (q < 4) this.cur[j * W + i] -= amp * Math.exp(-q * 1.6);
      }
    }
  }

  step() {
    const {W, H, cur, prev, c2, damp} = this;
    for (let j = 1; j < H - 1; j++) {
      const c = c2[j];
      const dm = damp[j];
      const row = j * W;
      for (let i = 1; i < W - 1; i++) {
        const k = row + i;
        const lap = cur[k - 1] + cur[k + 1] + cur[k - W] + cur[k + W] - 4 * cur[k];
        prev[k] = (2 * cur[k] - prev[k] + c * lap) * dm;
      }
    }
    this.prev = cur;
    this.cur = prev;
  }

  clear() {
    this.cur.fill(0);
    this.prev.fill(0);
  }
}
```

## File: `src/scene/Scene.tsx`

```tsx
import {type RefObject, useEffect, useRef, useState} from 'react';
import {Engine, type LayoutInfo} from './engine';
import {Fallback} from './Fallback';

type Props = {
  calm: boolean;
  engineRef: RefObject<Engine | null>;
  onReady: () => void;
  onLayout: (info: LayoutInfo) => void;
  onDiyas: (n: number) => void;
  onParallax: (x: number, y: number) => void;
};

/** Hosts the WebGL scene. Each mount gets its own canvas (StrictMode mounts twice in dev). */
export function Scene({calm, engineRef, ...cb}: Props) {
  const host = useRef<HTMLDivElement>(null);
  const cbRef = useRef(cb);
  cbRef.current = cb;
  const [failed, setFailed] = useState(false);

  useEffect(() => {
    const el = host.current!;
    let eng: Engine | null = null;
    try {
      eng = new Engine(el, {
        calm,
        onReady: () => cbRef.current.onReady(),
        onLayout: (i) => cbRef.current.onLayout(i),
        onDiyas: (n) => cbRef.current.onDiyas(n),
        onParallax: (x, y) => cbRef.current.onParallax(x, y),
      });
      setFailed(false);
    } catch (e) {
      console.warn('[palace] falling back to the still scene:', e);
      setFailed(true);
      cbRef.current.onReady();
    }
    engineRef.current = eng;
    const watch = new MutationObserver(() => {
      if (el.dataset.glFailed) {
        setFailed(true);
        cbRef.current.onReady();
      }
    });
    watch.observe(el, {attributes: true, attributeFilter: ['data-gl-failed']});
    return () => {
      watch.disconnect();
      eng?.dispose();
      engineRef.current = null;
    };
  }, [calm, engineRef]);

  return (
    <div ref={host} className="scene">
      {failed && <Fallback />}
    </div>
  );
}
```

## File: `src/scene/shaders.ts`

```ts
/* All drawing happens in "frame px" (the 1536×1024 painting) and is mapped to the window by the cover fit. */

const NOISE = /* glsl */ `
float hash(vec2 p){ p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
float vnoise(vec2 p){
  vec2 i = floor(p), f = fract(p); vec2 u = f * f * (3.0 - 2.0 * f);
  return mix(mix(hash(i), hash(i + vec2(1, 0)), u.x), mix(hash(i + vec2(0, 1)), hash(i + vec2(1, 1)), u.x), u.y);
}`;

export const FULL_VS = /* glsl */ `#version 300 es
in vec2 aPos;
void main(){ gl_Position = vec4(aPos * 2.0 - 1.0, 0.0, 1.0); }`;

/**
 * Sky + lake. Above the shoreline: the painted plate. Below it:
 * - the plate pushed around by the ripple height map and slow ambient swell;
 * - the palace and boat reflected about their waterlines (smeared, broken into painted bands, cooled);
 * - diya light streaks;
 * - a faint mist band on the far shore.
 */
export const BG_FS = /* glsl */ `#version 300 es
precision highp float;
uniform sampler2D uPlate, uHeight, uPalace, uBoat;
uniform vec2 uRes; uniform float uDpr; uniform vec3 uFit; uniform vec2 uPar;
uniform float uHorizon, uTime, uIntro;
uniform vec4 uPalRect; uniform float uPalBase; uniform vec4 uPalGrade;
uniform vec4 uBoatRect; uniform float uBoatLine; uniform float uBoatOn;
uniform vec4 uDiya[16]; uniform int uDiyaN;
out vec4 o;
const vec2 FR = vec2(1536.0, 1024.0);
${NOISE}
vec3 plate(vec2 f){ return texture(uPlate, f / FR).rgb; }
vec4 tap(sampler2D t, vec4 r, vec2 p){
  vec2 uv = (p - r.xy) / r.zw;
  if (uv.x < 0.0 || uv.y < 0.0 || uv.x > 1.0 || uv.y > 1.0) return vec4(0);
  return texture(t, uv);
}
void main(){
  vec2 win = vec2(gl_FragCoord.x, uRes.y * uDpr - gl_FragCoord.y) / uDpr;
  vec2 f = (win - uFit.yz) / uFit.x - uPar;
  vec3 col;
  if (f.y < uHorizon) {
    col = plate(f);
    // far-shore mist breathing along the hills
    float band = smoothstep(uHorizon - 90.0, uHorizon - 8.0, f.y) * (1.0 - smoothstep(uHorizon - 4.0, uHorizon + 2.0, f.y));
    float m = vnoise(vec2(f.x * 0.004 - uTime * 0.012, f.y * 0.02)) * vnoise(vec2(f.x * 0.011 + uTime * 0.02, 3.0));
    col = mix(col, vec3(0.95, 0.80, 0.74), band * m * 0.35);
  } else {
    float d = (f.y - uHorizon) / (FR.y - uHorizon);
    float persp = 0.2 + 0.8 * d;
    vec2 huv = vec2(f.x / FR.x, d);
    vec2 ts = vec2(1.0 / 256.0, 1.0 / 136.0);
    float hL = texture(uHeight, huv - vec2(ts.x, 0)).r, hR = texture(uHeight, huv + vec2(ts.x, 0)).r;
    float hU = texture(uHeight, huv - vec2(0, ts.y)).r, hD = texture(uHeight, huv + vec2(0, ts.y)).r;
    vec2 grad = vec2(hR - hL, hD - hU);
    // ambient swell in a fake ground plane: rows bunch up toward the horizon
    float z = 1.0 / (d + 0.035);
    float n1 = vnoise(vec2(f.x * 0.010 * (0.25 + d) + uTime * 0.05, z * 1.7 - uTime * 0.22));
    float n2 = vnoise(vec2(f.x * 0.023 * (0.25 + d) - uTime * 0.04, z * 3.1 - uTime * 0.31));
    vec2 swell = vec2((n1 - 0.5) * 3.2, (n2 - 0.5) * 1.6) * persp;
    vec2 disp = grad * 70.0 * persp + swell;
    vec2 sp = f + disp; sp.y = max(sp.y, uHorizon + 1.5);
    col = plate(sp);
    // slopes facing the low sun catch light, the others fall a touch into shadow
    float slope = -grad.y * 6.0 + grad.x * 2.0;
    col *= 1.0 + clamp(slope, -0.12, 0.18) * persp;

    // ── palace reflection ──
    float dist = f.y - uPalBase;
    if (dist > -1.0) {
      float wob = sin(f.y * 0.32 / (0.15 + d) + uTime * 1.25) * 0.9 * persp + sin(f.y * 0.11 / (0.15 + d) - uTime * 0.7) * 1.3 * persp;
      vec2 rp = vec2(f.x + disp.x * 1.8 + wob, uPalBase - dist + disp.y * 2.2 + 2.0);
      vec4 p = tap(uPalace, uPalRect, rp) * 0.4 + tap(uPalace, uPalRect, rp + vec2(0, 3)) * 0.35 + tap(uPalace, uPalRect, rp + vec2(0, 7)) * 0.25;
      float fade = exp(-max(dist, 0.0) / (uPalRect.w * 0.42));
      float brk = mix(0.5, 1.0, smoothstep(0.25, 0.7, vnoise(vec2(f.x * 0.02, z * 9.0 - uTime * 0.5))));
      vec3 pc = p.rgb / max(p.a, 1e-3);
      pc = mix(pc, uPalGrade.rgb, uPalGrade.a);
      pc = mix(pc, col, 0.3) * vec3(0.78, 0.83, 0.86);
      col = mix(col, pc, clamp(p.a * 0.8 * fade * brk, 0.0, 1.0));
      // contact shadow where the plinth meets the water
      if (f.x > uPalRect.x + uPalRect.z * 0.012 && f.x < uPalRect.x + uPalRect.z * 0.988)
        col *= 1.0 - 0.22 * (1.0 - smoothstep(0.0, 6.0, dist)) * step(-1.0, dist);
    }

    // ── boat reflection ──
    float bd = f.y - uBoatLine;
    if (uBoatOn > 0.5 && bd > -1.0) {
      float wob = sin(f.y * 0.45 / (0.15 + d) + uTime * 1.6) * 1.1 * persp;
      vec2 rp = vec2(f.x + disp.x * 2.0 + wob, uBoatLine - bd + disp.y * 2.0 + 1.0);
      vec4 p = tap(uBoat, uBoatRect, rp) * 0.5 + tap(uBoat, uBoatRect, rp + vec2(0, 3)) * 0.5;
      float fade = exp(-max(bd, 0.0) / (uBoatRect.w * 0.3));
      vec3 pc = p.rgb / max(p.a, 1e-3);
      pc = mix(pc, col, 0.35) * vec3(0.74, 0.8, 0.84);
      col = mix(col, pc, clamp(p.a * 0.72 * fade, 0.0, 1.0));
      if (f.x > uBoatRect.x + uBoatRect.z * 0.06 && f.x < uBoatRect.x + uBoatRect.z * 0.9)
        col *= 1.0 - 0.18 * (1.0 - smoothstep(0.0, 4.0, bd)) * step(-1.0, bd);
    }

    // ── diya light on the water ──
    for (int i = 0; i < 16; i++) {
      if (i >= uDiyaN) break;
      vec4 D = uDiya[i];
      vec2 q = f - D.xy;
      q.x += sin(f.y * 0.8 / (0.15 + d) + uTime * 5.0 + float(i)) * D.z * 0.09;
      float L = D.z * 3.2;
      float streak = exp(-pow(q.x / (D.z * 0.22), 2.0)) * exp(-pow((q.y - L * 0.45) / L, 2.0)) * smoothstep(-D.z * 0.3, 0.0, q.y);
      float brk = 0.55 + 0.45 * vnoise(vec2(f.x * 0.2, z * 14.0 - uTime * 0.9));
      float pool = exp(-dot(q / (D.z * vec2(2.2, 0.75)), q / (D.z * vec2(2.2, 0.75))));
      col += vec3(1.0, 0.6, 0.24) * D.w * (streak * 0.7 * brk + pool * 0.16);
    }
  }
  col = mix(vec3(0.957, 0.918, 0.847), col, uIntro);
  o = vec4(col, 1.0);
}`;

export const SPRITE_VS = /* glsl */ `#version 300 es
in vec2 aPos;
uniform vec2 uRes; uniform vec3 uFit;
uniform vec2 uCenter, uSize, uAnchor, uPar; uniform float uRot;
out vec2 vUV; out vec2 vFrame;
void main(){
  vec2 l = (aPos - uAnchor) * uSize;
  float c = cos(uRot), s = sin(uRot);
  vec2 f = uCenter + vec2(c * l.x - s * l.y, s * l.x + c * l.y) + uPar;
  vFrame = f;
  vec2 w = f * uFit.x + uFit.yz;
  vec2 clip = w / uRes * 2.0 - 1.0;
  gl_Position = vec4(clip.x, -clip.y, 0.0, 1.0);
  vUV = aPos;
}`;

/**
 * Premultiplied sprite with a light grade (haze toward the horizon colour, saturation, brightness),
 * an optional horizontal clip (boat hull sits in the water), and an optional wind warp that grows with
 * distance from an anchor (the bougainvillea trunk).
 */
export const SPRITE_FS = /* glsl */ `#version 300 es
precision highp float;
uniform sampler2D uTex; uniform vec4 uUV; uniform vec2 uTexPx;
uniform float uAlpha, uSat, uBright, uFlipX, uClipY;
uniform vec4 uHaze; uniform vec3 uTint; uniform float uTintAmt;
uniform float uWind; uniform vec2 uWindAnchor; uniform float uTime; uniform vec2 uGust;
in vec2 vUV; in vec2 vFrame;
out vec4 o;
void main(){
  if (vFrame.y > uClipY) discard;
  vec2 uv = vUV;
  if (uFlipX > 0.5) uv.x = 1.0 - uv.x;
  if (uWind > 0.0) {
    vec2 a = (uv - uWindAnchor) * uTexPx;
    float w = smoothstep(40.0, 700.0, length(a));
    float t = uTime;
    vec2 d = vec2(
      sin(t * 1.05 + uv.y * 5.0 + uv.x * 2.5) * 0.55 + sin(t * 2.3 + uv.x * 13.0 + uv.y * 4.0) * 0.22 + uGust.x,
      sin(t * 1.6 + uv.x * 9.0) * 0.32 + sin(t * 2.9 + uv.y * 17.0) * 0.12 + uGust.y);
    uv -= d * uWind * w / uTexPx;
  }
  vec4 c = texture(uTex, uUV.xy + clamp(uv, 0.0, 1.0) * uUV.zw);
  vec3 rgb = c.rgb;
  float l = dot(rgb, vec3(0.299, 0.587, 0.114));
  rgb = mix(vec3(l), rgb, uSat);
  rgb = mix(rgb, uHaze.rgb * c.a, uHaze.a);
  rgb = mix(rgb, uTint * c.a, uTintAmt);
  rgb *= uBright;
  float soft = 1.0 - smoothstep(uClipY - 1.5, uClipY, vFrame.y);
  o = vec4(rgb, c.a) * uAlpha * soft;
}`;

/**
 * The headline texture. Each letter rises from behind the roof parapet on its own delay; the same
 * horizontal mask line runs across the whole word.
 */
export const WORD_FS = /* glsl */ `#version 300 es
precision highp float;
uniform sampler2D uTex; uniform float uEdges[8]; uniform float uRise[7]; uniform float uClipY; uniform float uAlpha;
in vec2 vUV; in vec2 vFrame;
out vec4 o;
void main(){
  int li = 6;
  for (int i = 0; i < 7; i++) { if (vUV.x < uEdges[i + 1]) { li = i; break; } }
  float r = uRise[li];
  vec2 uv = vUV;
  uv.y -= (1.0 - r) * 1.45;
  if (uv.y < 0.0 || uv.y > 1.0) discard;
  float clip = 1.0 - smoothstep(uClipY - 2.0, uClipY, vFrame.y);
  o = texture(uTex, uv) * uAlpha * clip;
}`;

/** Diya flame: a flickering teardrop with a warm halo, drawn additively. */
export const FLAME_FS = /* glsl */ `#version 300 es
precision highp float;
uniform float uFlick; uniform float uAlpha; uniform float uTime; uniform float uSeed;
in vec2 vUV; in vec2 vFrame;
out vec4 o;
void main(){
  vec2 p = vUV * 2.0 - 1.0;            // −1..1, y down
  p.y += 0.35;
  float sway = sin(uTime * 9.0 + uSeed) * 0.06 + sin(uTime * 23.0 + uSeed * 2.0) * 0.03;
  p.x -= sway * (0.6 - p.y);
  // teardrop: narrow at the top
  float w = mix(0.07, 0.24, smoothstep(-0.95, 0.35, p.y));
  float core = smoothstep(1.0, 0.0, length(vec2(p.x / w, (p.y - 0.12) / 0.62)));
  float halo = exp(-dot(p, p) * 3.2);
  vec3 c = vec3(1.0, 0.93, 0.7) * pow(core, 1.4) * 1.3 + vec3(1.0, 0.55, 0.18) * core * 0.6 + vec3(1.0, 0.55, 0.22) * halo * 0.35;
  o = vec4(c * uFlick * uAlpha, 0.0);
}`;
```

## File: `src/scene/word.ts`

```ts
/** Renders the headline into a canvas (the GL word layer samples it) and reports each letter's span. */

export const WORD = 'UDAIPUR';
export const WORD_FONT = '"Bodoni Moda Variable", "Bodoni Moda", Didot, serif';
const WEIGHT = 520;
const TRACK = 0.05; // em

export type WordMetrics = {
  /** total advance width / cap height */
  ratio: number;
};

let metricsCache: WordMetrics | null = null;

function measureAt(ctx: CanvasRenderingContext2D, px: number) {
  ctx.font = `${WEIGHT} ${px}px ${WORD_FONT}`;
  const capH = ctx.measureText('H').actualBoundingBoxAscent;
  const widths = [...WORD].map((ch) => ctx.measureText(ch).width);
  const track = TRACK * px;
  const total = widths.reduce((a, b) => a + b, 0) + track * (WORD.length - 1);
  return {capH, widths, track, total};
}

export function wordMetrics(): WordMetrics {
  if (metricsCache) return metricsCache;
  const ctx = document.createElement('canvas').getContext('2d')!;
  const m = measureAt(ctx, 200);
  metricsCache = {ratio: m.total / m.capH};
  return metricsCache;
}

export function resetWordMetrics() {
  metricsCache = null;
}

export type WordTexture = {
  canvas: HTMLCanvasElement;
  /** quad size and the cap box inside it, in canvas px */
  edges: number[]; // 8 normalised x boundaries between letters
  capTopPx: number;
  capHPx: number;
  widthPx: number;
  heightPx: number;
  padX: number;
};

/** Draw the word so that its cap height is capPx device pixels. */
export function renderWord(capPx: number, canvas = document.createElement('canvas')): WordTexture {
  const probe = canvas.getContext('2d')!;
  // find the font size that gives this cap height
  const m200 = measureAt(probe, 200);
  const px = (200 * capPx) / m200.capH;
  const ctx = probe;
  const m = measureAt(ctx, px);
  const padX = Math.ceil(px * 0.08);
  const padTop = Math.ceil(m.capH * 0.12);
  const padBot = Math.ceil(m.capH * 0.08);
  const W = Math.ceil(m.total + padX * 2);
  const H = Math.ceil(m.capH + padTop + padBot);
  canvas.width = W;
  canvas.height = H;
  ctx.clearRect(0, 0, W, H);
  ctx.font = `${WEIGHT} ${px}px ${WORD_FONT}`;
  ctx.textBaseline = 'alphabetic';
  const base = padTop + m.capH;
  const grad = ctx.createLinearGradient(0, padTop, 0, base);
  grad.addColorStop(0, '#36283f');
  grad.addColorStop(0.55, '#45304a');
  grad.addColorStop(1, '#6a4656');
  ctx.fillStyle = grad;
  let x = padX;
  const starts: number[] = [];
  const ends: number[] = [];
  [...WORD].forEach((ch, i) => {
    starts.push(x);
    ctx.fillText(ch, x, base);
    x += m.widths[i];
    ends.push(x);
    x += m.track;
  });
  // boundaries halfway through each gap; first and last at the canvas edges
  const edges = [0];
  for (let i = 0; i < WORD.length - 1; i++) edges.push((ends[i] + starts[i + 1]) / 2 / W);
  edges.push(1);
  return {canvas, edges, capTopPx: padTop, capHPx: m.capH, widthPx: W, heightPx: H, padX};
}
```

## File: `src/ui/Copy.tsx`

```tsx
export function DiyaButton({count, onFloat}: {count: number; onFloat: () => void}) {
  const label = count === 0 ? 'Tap the lake to float a diya' : `${count} ${count === 1 ? 'diya' : 'diyas'} afloat · make a wish`;
  return (
    <button type="button" className="diya-btn" onClick={onFloat} data-lit={count > 0 || undefined}>
      <span className="diya-ico" aria-hidden="true">
        <svg viewBox="0 0 20 20">
          <path className="flame" d="M10 2.2c1.9 2.3 2.9 4 2.9 5.4A2.9 2.9 0 0 1 10 10.5a2.9 2.9 0 0 1-2.9-2.9c0-1.4 1-3.1 2.9-5.4z" />
          <path d="M2.5 11.5h15c-.8 3.4-3.7 5.6-7.5 5.6s-6.7-2.2-7.5-5.6z" fill="currentColor" />
        </svg>
      </span>
      <span aria-live="polite">{label}</span>
    </button>
  );
}
```

## File: `src/ui/Nav.tsx`

```tsx
import {useEffect, useState} from 'react';
import {type SunState, sunState} from '../lib/sun';

export function ArchMark({className = ''}: {className?: string}) {
  // a cusped (scalloped) arch with the low sun inside it
  return (
    <svg className={className} viewBox="0 0 32 36" aria-hidden="true">
      <path
        d="M4 35V16c0-3 1.6-4.2 3.4-4.4C7.6 9 9.4 7.6 11.4 7.8 12.2 5 14 3.6 16 2c2 1.6 3.8 3 4.6 5.8 2-.2 3.8 1.2 4 3.8 1.8.2 3.4 1.4 3.4 4.4v19"
        fill="none"
        stroke="currentColor"
        strokeWidth="1.6"
        strokeLinejoin="round"
      />
      <path d="M9.5 27a6.5 6.5 0 0 1 13 0" fill="currentColor" opacity=".9" />
      <path d="M7 30.5h18M9 33h14" stroke="currentColor" strokeWidth="1.3" strokeLinecap="round" />
    </svg>
  );
}

function SunArc({s}: {s: SunState}) {
  const th = Math.PI * (1 - s.dayT);
  const x = 17 + 14 * Math.cos(th);
  const y = 15 - 12 * Math.sin(th);
  return (
    <svg className="sun-arc" viewBox="0 0 34 18" aria-hidden="true">
      <path d="M3 15a14 12 0 0 1 28 0" fill="none" stroke="currentColor" strokeWidth="1" strokeDasharray="1.5 2.2" opacity=".55" />
      <path d="M1 15.5h32" stroke="currentColor" strokeWidth="1" opacity=".4" />
      {s.isDay ? <circle cx={x} cy={y} r="2.8" className="sun-dot" /> : <circle cx="17" cy="15.5" r="2.2" className="sun-dot is-down" />}
    </svg>
  );
}

function SunChip() {
  const [s, set] = useState(() => sunState());
  useEffect(() => {
    const id = window.setInterval(() => set(sunState()), 15000);
    return () => window.clearInterval(id);
  }, []);
  return (
    <div className="chip" role="status" aria-label={`Udaipur, ${s.time} India time. ${s.line}`}>
      <span className="chip-place">
        Udaipur <span className="chip-dim">24.58° N</span>
      </span>
      <span className="chip-sep" />
      <span className="chip-time">
        {s.time} <span className="chip-dim">IST</span>
      </span>
      <span className="chip-sep chip-sep-sun" />
      <SunArc s={s} />
      <span className="chip-line">{s.line}</span>
    </div>
  );
}

export function Nav() {
  return (
    <header className="nav">
      <a className="brand" href="#" aria-label="saanjh, slow journeys in Rajasthan">
        <ArchMark className="brand-mark" />
        <span className="brand-word">saanjh</span>
      </a>
      <SunChip />
      <div className="nav-right">
        <nav className="links" aria-label="Primary">
          <a href="#journeys">Journeys</a>
          <a href="#stays">Stays</a>
          <a href="#journal">Journal</a>
        </nav>
        <a className="plan" href="#plan">
          <span>Plan a journey</span>
          <svg viewBox="0 0 16 16" aria-hidden="true">
            <path d="M3 8h9M8.5 4.5 12 8l-3.5 3.5" fill="none" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round" />
          </svg>
        </a>
      </div>
    </header>
  );
}
```

## File: `src/App.tsx`

```tsx
import {useCallback, useMemo, useRef, useState} from 'react';
import type {Engine, LayoutInfo} from './scene/engine';
import {Scene} from './scene/Scene';
import {DiyaButton} from './ui/Copy';
import {Nav} from './ui/Nav';

export default function App() {
  const hero = useRef<HTMLElement>(null);
  const engine = useRef<Engine | null>(null);
  const [ready, setReady] = useState(false);
  const [diyas, setDiyas] = useState(0);
  const calm = useMemo(() => window.matchMedia('(prefers-reduced-motion: reduce)').matches, []);

  const onLayout = useCallback((i: LayoutInfo) => {
    const s = hero.current?.style;
    if (!s) return;
    s.setProperty('--word-l', `${i.wordLeft}px`);
    s.setProperty('--word-r', `${i.wordRight}px`);
    s.setProperty('--word-base', `${i.wordBaseline}px`);
    s.setProperty('--word-top', `${i.wordCapTop}px`);
    s.setProperty('--pal-base', `${i.palaceBase}px`);
  }, []);
  const onParallax = useCallback((x: number, y: number) => {
    const s = hero.current?.style;
    if (!s) return;
    s.setProperty('--wpx', `${x.toFixed(2)}px`);
    s.setProperty('--wpy', `${y.toFixed(2)}px`);
  }, []);

  return (
    <main ref={hero} className="hero" data-ready={ready || undefined}>
      <Scene calm={calm} engineRef={engine} onReady={() => setReady(true)} onLayout={onLayout} onDiyas={setDiyas} onParallax={onParallax} />
      <Nav />
      <h1 className="sr-only">Udaipur: seven slow days on the lakes, with saanjh</h1>
      <div className="word-label" aria-hidden="true">
        <span className="deva">उदयपुर</span>
        <span className="word-meta">City of Lakes · est. 1559</span>
      </div>
      <p className="caption">
        <span className="caption-dot" aria-hidden="true" />
        Gangaur Ghat, Lake Pichola
      </p>
      <DiyaButton count={diyas} onFloat={() => engine.current?.floatDiya()} />
    </main>
  );
}
```

## Design notes (context, not instructions to change anything)

- **Everything lives in one 1536 × 1024 frame.** Every layer, crop box, waterline and spawn point is in "frame px", the space the six paintings share. `fit()` in `src/scene/layout.ts` scales that frame to cover the window, centres it horizontally and **pins it to the bottom**, so on a wide window only empty sky is trimmed and the lake, steps and palace stay in shot. `toWin`/`toFrame` convert between the two spaces, and the pointer, clicks, diyas and bracts are all worked out in frame px.
- **The word and the palace are sized as one group.** `layout()` picks a group scale `g` so that the cap top of UDAIPUR clears the nav by 20 px, the palace fits 96 % of the visible width, and `g` stays between 0.36 and 1.08. That is why the group is smaller on a short, wide window. The word's baseline sits `OVER` (36 %) of its cap height below the central dome's top, so the domes cover only the bottom third of the letters. A deeper overlap hides the middle "I" completely. Each letter rises out of a mask at the palace parapet (`word.clip`). The cap height is capped by width too (`capByWidth`), using the word's measured width-to-cap ratio from `wordMetrics()`, which is re-measured once Bodoni Moda has loaded.
- **The reflections are not sprites.** Below the shoreline, `BG_FS` reads the palace and boat textures again, mirrored about their waterlines (`uPalBase` and the boat's lane), smeared down with three taps, broken into painted bands by value noise, cooled, and faded with distance. They are displaced by the same ripple height map as the plate, so a wake, a diya, a bract landing or a fish rising bends the reflection exactly where it happens. A thin contact shadow darkens the water where the plinth meets it.
- **The lake fakes its perspective on a flat grid.** `Ripples` is a damped wave equation on a 256 × 136 grid in screen space, stepped at a fixed 60 Hz no matter the frame rate. Its cells are twice as wide as they are tall, so rings read as ellipses. The wave speed (`c2`) and damping change by row, so rings near the shore are smaller and slower and die out sooner. `Ripples.depth()` (0 at the shoreline, 1 at the bottom of the frame) also scales every splash radius, so a diya near the shore makes a small ring and one near the steps a big one. `dropPlate()` shifts each splash by the difference between its layer's parallax and the plate's, so a ring lands under the thing that made it even while the layers are offset.
- **Parallax is per layer, in frame px at the window edge.** `PAR` runs from 4 (the plate) through 6 (the word), 8 (the palace and the water) and 12 (the birds) to 24 (the steps) and 30 (the bougainvillea). Vertical parallax is half the horizontal. The DOM label under the word follows the word's own shift through `--wpx`/`--wpy`, written by `onParallax` every frame, so it never drifts off the letters. Bracts blend their depth from the bougainvillea's to the water's as they settle.
- **Draw order is the depth order.** One frame draws the sky and lake, the word (behind the palace), the palace (graded toward the rose horizon haze), the boat and diyas from far to near (the hull clipped at its waterline so it sits in the water), the pigeons, then the steps, the bougainvillea (with a wind warp that grows with distance from its trunk anchor, plus a gust when the cursor brushes it) and the falling bracts. All sprites are premultiplied and share `SPRITE_FS`. The diya flames are additive (`FLAME_FS`).
- **It protects itself on slow machines.** The device pixel ratio is capped at 1.5. After the first 2.5 s, if 120 frames average more than 24 ms, the cap drops to 80 % of the current ratio and the canvas is resized. Diyas are capped at 14 (the oldest goes first) and each lasts about 78 s, and at most 14 bracts are in the air. Each mount builds its own canvas and loses its context on dispose, so React StrictMode's double mount in development is safe. If WebGL2 is missing or loading fails, `Scene` swaps in `Fallback`, the same composition as plain `<img>` tags with a DOM word.
- **Making it yours:** the nav links and the "Plan a journey" pill are in `src/ui/Nav.tsx`, the hidden `h1`, the word label and the caption are in `src/App.tsx`, and the headline text is `WORD` in `src/scene/word.ts` (the rise stagger in `engine.ts` assumes seven letters). The live chip's place, coordinates and time zone are `UDAIPUR` in `src/lib/sun.ts`; golden hour starts 55 minutes before sunset. A different place means new paintings, new numbers in `layers.json` and new constants in `layout.ts`.
