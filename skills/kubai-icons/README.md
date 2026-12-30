<p align="center">
  <img src="site/src/app/icon.svg" width="72" height="72" alt="" />
</p>

<h1 align="center">Kubai Icons</h1>

<p align="center">
  <strong>An agent skill that draws animated icons in one consistent style.</strong><br />
  It comes with more than 5,600 open-source icons for React, Vue, Svelte, Solid, SwiftUI, Flutter, Go, Rust and plain JavaScript.
</p>

<p align="center">
  <a href="#install-the-skill">Install the skill</a> ·
  <a href="https://icons.kubai.design/icons/">Browse the icons</a> ·
  <a href="#use-the-icons">Use them in code</a> ·
  <a href="https://icons.kubai.design/docs/">Docs</a>
</p>

<p align="center">
  <img src="assets/hover.webp" alt="Sixteen icons opening one after another on hover: a folder opens, an envelope unseals, a calendar turns a page, a lock springs open, a gear turns" />
</p>

<p align="center"><strong>Sponsors</strong></p>

<p align="center">
  <a href="https://www.airfoil.studio/careers?utm_source=kubai-icons" rel="sponsored">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/readme/sponsor-airfoil-dark.png">
      <source media="(prefers-color-scheme: light)" srcset="assets/readme/sponsor-airfoil-light.png">
      <img src="assets/readme/sponsor-airfoil-light.png" alt="Airfoil" width="196">
    </picture>
  </a>
  <a href="https://lody.ai/?utm_source=kubaiicons" rel="sponsored">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/readme/sponsor-lody-dark.png">
      <source media="(prefers-color-scheme: light)" srcset="assets/readme/sponsor-lody-light.png">
      <img src="assets/readme/sponsor-lody-light.png" alt="Lody" width="196">
    </picture>
  </a>
  <a href="https://x.com/Kubai087/status/2120923602031919194" rel="nofollow">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/readme/sponsor-open-dark.png">
      <source media="(prefers-color-scheme: light)" srcset="assets/readme/sponsor-open-light.png">
      <img src="assets/readme/sponsor-open-light.png" alt="Your product here" width="196">
    </picture>
  </a>
  <a href="https://x.com/Kubai087/status/2120923602031919194" rel="nofollow">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/readme/sponsor-open-dark.png">
      <source media="(prefers-color-scheme: light)" srcset="assets/readme/sponsor-open-light.png">
      <img src="assets/readme/sponsor-open-light.png" alt="Your product here" width="196">
    </picture>
  </a>
</p>

## What's included

| Part | What you get |
| --- | --- |
| **Agent skill** | The rules, engine and self-check behind every icon in the library. With the skill installed, Claude Code, Codex or another coding agent can draw the icons a product needs in the same style. |
| **Icon library** | More than 5,600 icons in three styles, covering over 1,550 objects, with badged and slashed "off" versions. Available for React, Vue, Svelte, Solid, SwiftUI, Flutter, Go (MyGo and NSGo), Rust, plain JavaScript, web components and static SVG. MIT licensed. |
| **Website** | [icons.kubai.design](https://icons.kubai.design/), in 16 languages. Icons can be searched by name, shape or meaning, recolored and reshaped, copied as code or as a prompt for an agent, downloaded as SVG or PNG, and saved as a collection in a ZIP file. |

## Install the skill

Send the following prompt to your agent:

```text
Install the Kubai Icons skill for me:
clone https://github.com/kubai087/kubai-icons into your skills folder as kubai-icons
(~/.claude/skills in Claude Code, ~/.agents/skills in Codex;
if it's already there, pull the latest version instead),
make sure SKILL.md exists in that folder, and tell me when it's ready.
```

Restart the agent to load the skill. An agent without skill support can read `SKILL.md` from the cloned folder and follow it.

> [!TIP]
> The skill requires careful geometry and several rounds of reviewing its own screenshots, so it needs a capable model that can read images. We recommend **Claude Opus 5.6** or **Claude Opus 5.5**; the skill was developed and blind-tested with Opus 5.5. Other models, such as GPT in Codex, can use the same skill. In Claude Code, run `claude --model claude-opus-5-6` or `claude --model claude-opus-5-5`.

<details>
<summary><strong>Manual installation</strong></summary>

<br />

Clone the repository into your skills folder. In Codex, use `~/.agents/skills` instead.

```bash
git clone https://github.com/kubai087/kubai-icons.git ~/.claude/skills/kubai-icons
```

Alternatively, download `kubai-icons-v*.zip` from the [skill release](https://github.com/kubai087/kubai-icons/releases/tag/v3.11.1) and unzip it there:

```bash
unzip kubai-icons-v*.zip -d ~/.claude/skills/
```

The agent loads the skill the next time it starts.

For a skill marketplace that requires a version and display names in `SKILL.md`, upload `kubai-icons-v*-platform.zip` from the same release. It includes those fields at the top of the frontmatter.

</details>

## Ask for icons

Describe the icons you need in plain language. The skill responds to any request about icons and does not have to be named. For example:

- "Read this repository and draw dynamic icons for its main features."
- "Add a scissors icon and a map icon to this set."
- "We need an icon for Export that matches the others."
- "Give me static SVG files I can drop into Figma."
- "Draw two-tone solid icons for our app's tab bar."
- "Draw line icons for our toolbar, at a stroke width of 1.5."

The agent then:

1. Reads the rules and writes one line per feature: an everyday object and what it does on hover ("a folder opens", "a lock springs open").
2. Draws each icon after the closest existing one, reusing the engine.
3. Runs the self-check beside existing icons, compares sizes, outlines, layers and colors, and repeats until every item on the checklist passes.

To start an icon set for your own product, the skill copies the engine, gallery and self-check into your project and works there.

### Three styles

The skill draws in any of three styles and asks which one to use when the request does not make it clear.

| Style | Looks | Delivers | Rules |
| --- | --- | --- | --- |
| Layered (default) | Folder-like back and front pieces, outside outlines, shadows, hover motion | Animated SVG + JS, or static SVG | [`PROMPT.md`](PROMPT.md) |
| Two-tone solid | Solid shapes on a 16 grid: a light body with accents in the brand colour; hover motion that acts out what the icon means | Static SVG, or SVG + JS for the motion | [`styles/duotone/`](styles/duotone), also released on its own as the `kubai-duotone` skill |
| Line | Strokes on a 24 grid whose width follows the text weight (0.5 to 3) and whose corners reshape anywhere from round to sharp; four variants from one drawing (line, line two-tone, solid, solid tint); hover motion that acts out what the icon means | Static SVG, or SVG + JS for the motion | [`styles/line/`](styles/line), also released on its own as the `kubai-line` skill |

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/readme/duotone-dark.png">
    <source media="(prefers-color-scheme: light)" srcset="assets/readme/duotone-light.png">
    <img src="assets/readme/duotone-light.png" alt="Sixty-four two-tone solid icons in four rows, from a folder, a calendar and a camera to a rocket, a flask and a planet, and variants with a plus, a check, a sparkle or an off slash" width="720">
  </picture>
</p>

The skill uses the two-tone style for requests that mention "solid", "filled", "two-tone" or "duotone" icons, or small icons for an app's interface. The style has 822 icons, of which the image shows a selection.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/readme/line-dark.png">
    <source media="(prefers-color-scheme: light)" srcset="assets/readme/line-light.png">
    <img src="assets/readme/line-light.png" alt="Sixteen line icons, among them a house, a gear, a calendar, a map pin and a rocket, each in four variants: line, line two-tone, solid and solid tint" width="720">
  </picture>
</p>

The skill uses the line style for requests that mention "line", "outline" or "stroke" icons, icons in the manner of SF Symbols, or a stroke width that matches the text. The style has 1,663 icons. The image shows sixteen of them in the four variants, from top to bottom: line, line two-tone, solid and solid tint.

<p align="center">
  <img src="assets/skill.webp" alt="Six icons on hover: an alarm clock rings, a notebook opens, a scan line sweeps a QR code, a door opens to an exit arrow, a calculator key presses, a compass needle settles north" />
</p>

<p align="center"><sub>Drawn in a blind test by a new Claude session given only <code>SKILL.md</code> and <code>PROMPT.md</code>. Gaps found in each blind test are then closed in the rules.</sub></p>

## Use the icons

| Package | For |
| --- | --- |
| [`kubai-icons-react`](packages/react) | React 18+ and Next.js, server rendering included |
| [`kubai-icons-vue`](packages/vue) | Vue 3 and Nuxt |
| [`kubai-icons-svelte`](packages/svelte) | Svelte 5.20+ and SvelteKit |
| [`kubai-icons-solid`](packages/solid) | Solid 1.9+ and SolidStart |
| [`kubai-icons-react-native`](packages/react-native) | React Native 0.79+ and Expo: the layered, two-tone and line styles and their motion |
| [`kubai-icons`](packages/core) | Any page: a framework-free API and the `<kubai-icon>` web component |
| [`kubai-icons-static`](packages/static) | Standalone SVG files for `<img>`, design tools and CDNs (for Apple apps, use the Swift package below) |
| [`KubaiIcons`](packages/swift) (Swift Package) | SwiftUI on iOS, macOS, visionOS, tvOS and watchOS: every style, drawn and animated natively |
| [`kubai_icons`](packages/flutter) (pub.dev) | Flutter 3.32+ on every platform it runs on: every style, drawn and animated natively |
| [`kubai-icons`](packages/rust) (crates.io, by [@ahonn](https://github.com/ahonn)) | Any Rust program that draws SVG: every style and its hover motion, frame by frame |
| [`kubai-icons-nsh`](packages/nsh) (crates.io) | [Native Shell](https://github.com/longbridge/nsh) (NSH) apps in Rust and TSX: every style and its hover motion, drawn by NSH with no web view |
| [Kubai Icons for MyGo](packages/mygo) (Go module, by [@houko](https://github.com/houko)) | [MyGo](https://github.com/egoist/mygo) native UI: every style and its hover motion, drawn by MyGo with no web view |
| [Kubai Icons for NSGo](packages/nsgo) (Go module) | [NSGo](https://github.com/nsgo-dev/nsgo) native UI on desktop, mobile and the web: every style and its hover motion, drawn by the platform with no web view |

```bash
npm i kubai-icons-react
```

```tsx
import { Folder, CalendarCheck } from "kubai-icons-react";

// 24px, follows the text color
<Folder />

// Any CSS color, the soft look, a green badge
<CalendarCheck size={32} color="#22C55E" variant="soft" badgeColor="semantic" />

// Plays when the button is hovered
<button data-kubai-trigger>
  <Folder size={18} trigger="parent" /> Open
</button>

// Plays from the closest button, link, tab or menu item; stays still elsewhere
<a href="/files">
  <span><Folder size={18} trigger="auto" /></span> Files
</a>
```

Without a build step, one script tag loads any icon on demand:

```html
<script type="module" src="https://cdn.jsdelivr.net/npm/kubai-icons@0/dist/cdn/element.js"></script>
<kubai-icon name="folder-plus" size="32" color="#6366F1"></kubai-icon>
```

- **Meaningful motion.** Each icon moves like the object it shows: a folder opens, an envelope unseals, a calendar turns to the next day. Hover, focus, a tap, a parent element or your own state can start the motion.
- **One accent color.** Gradients, outlines, marks and shadows derive from a single color through CSS, so icons follow `currentColor` and can be recolored without script.
- **Small bundles.** Each icon is a side-effect-free ES module with pre-rendered markup and support for server rendering. The small runtime works only while an icon is moving.

### Sharp on 1x screens

High-density screens show every size sharply. On 1x screens, where one CSS pixel is one device pixel, three choices keep edges crisp:

- **Line icons at 24px.** They are drawn on a 24 grid, so at 24px with the default stroke width their straight strokes land on whole pixels. At 16 and 20px the strokes fall between pixels and look softer.
- **Layered icons at 20px and up.** Icons with many small parts, such as dashed routes, lose their detail at 16px.
- **No fractional transforms on the icon or its parents.** Layout (flexbox, grid, margins) is snapped to whole pixels, but transforms are not: `translate(-50%)` on an odd-sized box, `scale()`, or a transition that stops between pixels leaves the icon on a half pixel. A 24px line icon moved half a pixel this way loses about a third of its fully solid pixels. Center icons with flexbox, grid or margins instead.

Icons and their code can be found on the [website](https://icons.kubai.design/icons/). Guides for every package are in the [documentation](https://icons.kubai.design/docs/).

**Line style.** For the line icons (`kubai-icons-react/line`, `kubai-icons-vue/line`, `kubai-icons-svelte/line`, `kubai-icons-solid/line`, `kubai-icons-react-native/line` and `kubai-icons/line`), the [style engine](https://icons.kubai.design/docs/guides/style-engine/) reshapes the set anywhere from `round` (0) through `neutral` and `crisp` to `sharp` (100). Choose a look in the [icon browser](https://icons.kubai.design/icons/?style=line) and run `npx kubai-icons-style@latest sharp` in your project root to redraw the icons you import.

**Iconify.** The line and two-tone icons are available on Iconify as [`kubai-line`](https://icon-sets.iconify.design/kubai-line/) and [`kubai-duotone`](https://icon-sets.iconify.design/kubai-duotone/), updated after each release, and in Iconify's plugin for Figma. They are static; the packages above add the motion. The [Iconify guide](https://icons.kubai.design/docs/guides/iconify/) covers the components, Tailwind CSS, UnoCSS, the Iconify API and the Figma plugin.

**Go.** [Kubai Icons for MyGo](packages/mygo) and [Kubai Icons for NSGo](packages/nsgo) are Go modules with the layered, two-tone and line icons and their hover motion, drawn natively. The MyGo port was written by [@houko](https://github.com/houko), and the NSGo package is built on its generator; [@Peek-A-Booo](https://github.com/Peek-A-Booo) added the two-tone and line icons to both.

**Rust.** The [`kubai-icons`](packages/rust) crate writes any icon, at rest or at any moment of its motion, as an SVG string for a renderer such as `resvg`. It was written by [@ahonn](https://github.com/ahonn). For [Native Shell](https://github.com/longbridge/nsh) apps, [`kubai-icons-nsh`](packages/nsh) has components for Rust and TSX that are built on it.

## How an icon is built

Every icon is a back piece, optional white content and a front piece, like a folder holding a sheet of paper. Outlines sit outside the fill, so shapes keep their full size. Every gradient, outline and shadow derives from one accent color, so a single value repaints the whole icon. Each part has exactly two keyframes, rest and hover.

<p align="center">
  <img src="assets/palettes.webp" alt="Eight icons moving through seven palettes: one color per icon, five clear tones, and black" />
</p>

The complete rules are in [`PROMPT.md`](PROMPT.md).

## Reference

<details>
<summary><strong>What the skill ships</strong></summary>

<br />

| Part | What it does for the model |
| --- | --- |
| [`PROMPT.md`](PROMPT.md) | The rules, each one a hard requirement: canvas and keylines, layers, corners and outlines, light, color, marks and motion. |
| [`src/engine.js`](src/engine.js) | Color derivation, outside outlines, gradients, shadows, interpolation and palettes, already built. New icons reuse them instead of reinventing them. |
| [`src/icons.js`](src/icons.js) | 66 worked examples. Each new icon starts from the closest one in structure. |
| [`scripts/check.mjs`](scripts/check.mjs) | A headless self-check: rest, hover, every moment in between, 24px, 28px and every palette, plus a list of findings against the rules that can be measured ([`scripts/measure.js`](scripts/measure.js)). |

`index.html` opens a local gallery of these 66 examples. The full library is on the [website](https://icons.kubai.design/icons/).

</details>

<details>
<summary><strong>Export static SVG</strong></summary>

<br />

This exports the skill's own icons, whose names and palettes are in Chinese. For the library, download from the [website](https://icons.kubai.design/icons/) or use [`kubai-icons-static`](packages/static).

```bash
node scripts/export.mjs --only 文件夹,日历 --palette 薄荷 --out icons/
```

| Option | What it does |
| --- | --- |
| `--palette` | 彩色 (default), 蓝灰, 青瓷, 薄荷, 薰衣草, 杏色 or 黑色. |
| `--accent #hex` | Paints every icon in one accent color. |
| `--state hover` | Exports the end of the hover instead of the rest pose. |
| `--size 96` | Width and height in pixels. |
| `--pad 2.5` | Room around the canvas, in icon units, so the shadow is not cut off. |
| `--out dir` | Where the files go; `export/` by default. |

</details>

<details>
<summary><strong>Two-tone solid style</strong></summary>

<br />

Everything for this style is in [`styles/duotone/`](styles/duotone): the rules, the geometry kit, 822 examples with their hover motion (48 of them variants with a badge: plus, minus, check, x, sparkle or an off slash), a self-check and an export script. Names are in English. [`CHANGELOG.md`](styles/duotone/CHANGELOG.md) records each change and the problem behind it.

It is also a skill of its own, `kubai-duotone`. To install this style alone, download `kubai-duotone-v*.zip` from the [skill release](https://github.com/kubai087/kubai-icons/releases/tag/v3.11.1) and unzip it into your skills folder:

```bash
unzip kubai-duotone-v*.zip -d ~/.claude/skills/
```

It is not needed when the whole repository is installed as `kubai-icons`, because that skill sends two-tone requests to the same files.

```bash
node styles/duotone/check.mjs --only mail --with folder,lock     # sheets and findings.md in styles/duotone/check-out/
node styles/duotone/export.mjs --only folder,lock --size 24 --out icons/
node styles/duotone/export.mjs --primary #0EA5E9 --out icons/   # another brand colour; the light tone follows it
```

The self-check measures what the rules can measure: whether each icon fills its keyline, how much of it is the primary colour, whether it uses both tones, and whether neighbouring parts touch or keep a gap of exactly 1.

</details>

<details>
<summary><strong>Line style</strong></summary>

<br />

Everything for this style is in [`styles/line/`](styles/line): the rules, the geometry kit, the style engine (`styles.mjs`), 1,663 examples with their hover motion, the four variants, a self-check and an export script. Names are in English. [`CATALOG.md`](styles/line/CATALOG.md) lists the icons with the Kubai Icons and SF Symbols names they match, and [`CHANGELOG.md`](styles/line/CHANGELOG.md) records each change and the problem behind it.

It is also a skill of its own, `kubai-line`. To install this style alone, download `kubai-line-v*.zip` from the [skill release](https://github.com/kubai087/kubai-icons/releases/tag/v3.11.1) and unzip it into your skills folder:

```bash
unzip kubai-line-v*.zip -d ~/.claude/skills/
```

It is not needed when the whole repository is installed as `kubai-icons`, because that skill sends line requests to the same files.

```bash
node styles/line/check.mjs --only lock --out check-out/lock    # sheets and findings.md
node styles/line/check.mjs --changed                           # only the icons changed since they last passed
node styles/line/export.mjs --only lock,camera --stroke 1.5 --out icons/
node styles/line/export.mjs --variant line-duo --color #0EA5E9 --out icons/   # the light tone follows the colour
```

The self-check draws every icon at each stroke width from 1.5 to 2.5 and measures what the rules can measure: the keyline it fills, the canvas, gaps between parts, how much ink each part carries, stroke widths, whether straight edges fall on whole pixels at the regular width, the optical centre, and whether the motion leaves the canvas.

</details>

<details>
<summary><strong>Run the self-check</strong></summary>

<br />

Needs Node.js 18 or later. The self-checks also need Chrome, Chromium or Edge, run headless; the exports work without a browser (the layered style then needs `npm install jsdom`).

```bash
node scripts/check.mjs --only 剪刀,地图 --with 文件夹,邮件,下载
```

| Option | What it does |
| --- | --- |
| `--only` | Checks only these icons. Without it, the whole set. |
| `--with` | Adds existing icons beside them for comparison. |
| `--accent #F59E0B` | Paints every icon in one accent color, to check marks on light accents. |
| `--scale 3` | Renders every sheet at 3×, to look for seams. |
| `--out dir` | Writes the screenshots somewhere other than `check-out/`. |

Besides the screenshots it writes `findings.md`: each icon measured against the rules that can be measured, such as motion that stops dead or jumps, size and centring, line widths, thin gaps, outlines that peek out or meet in a spike, and edges with no outline. Each finding points at a likely problem to confirm on the screenshots.

`CHROME` overrides the browser path. The animations in this README come from `node scripts/media.mjs`, which also needs `ffmpeg` and `img2webp`, and the still images from `node tools/readme-images.mjs`.

</details>

<details>
<summary><strong>Work on the library and website</strong></summary>

<br />

Needs Node.js 20 or later; the contact sheets also need Chrome.

```bash
npm install
npm run build        # every package, from icons/ and badges/
npm run validate     # names, metadata and markup of every icon
npm test
node tools/check.mjs --only folder,mail --with download   # contact sheets in check-out/lib
npm run audit        # scores every icon against the rules, in check-out/audit
npm run site:dev     # the website
```

Each icon is one module in [`icons/`](icons); [`docs/authoring.md`](docs/authoring.md) explains the format, and [`docs/review.md`](docs/review.md) how icons are reviewed. The website is a static Next.js export in [`site/`](site). The Swift package in [`packages/swift`](packages/swift) has its own tests, which need Xcode; [CONTRIBUTING.md](CONTRIBUTING.md#the-swift-package) shows how to run them. The Flutter package in [`packages/flutter`](packages/flutter) has tests of its own too; [CONTRIBUTING.md](CONTRIBUTING.md#the-flutter-package) shows how to run them. So does the Rust package in [`packages/rust`](packages/rust), which needs Rust; see [CONTRIBUTING.md](CONTRIBUTING.md#the-rust-package). The Go packages in [`packages/mygo`](packages/mygo) and [`packages/nsgo`](packages/nsgo) are generated by [`packages/go/generate.mjs`](packages/go/generate.mjs) and tested with Go; [CONTRIBUTING.md](CONTRIBUTING.md#the-go-packages) shows how.

</details>

## Contributing

- **Improve the skill.** Report an unclear rule, run a blind test in a new session, or fix a script. Rule changes start from an issue.
- **Add an icon.** Draw it with the skill or by hand as a module in `icons/`, check it with `tools/check.mjs`, and open a pull request. Merged icons are credited to you on the website.
- **Submit an icon without a pull request.** The [submission page](https://icons.kubai.design/icons/submit/) checks your files and prepares an issue.
- **Request an icon.** Open an [icon request](https://github.com/kubai087/kubai-icons/issues/new?template=icon-request.yml) with the object and what it should do on hover.

See [CONTRIBUTING.md](CONTRIBUTING.md) and the [code of conduct](CODE_OF_CONDUCT.md). Security issues go through [SECURITY.md](SECURITY.md).

## Contributors

Special thanks to [@houko](https://github.com/houko) (小莫) for [Kubai Icons for MyGo](packages/mygo), first published as [yldm-tech/mygo-kubai-icons](https://github.com/yldm-tech/mygo-kubai-icons), the first port of the icons to Go. Its generator renders every icon with this library's own code at keyframes along its motion, so that a Go app draws the icons and their hover motion natively, as close to the web as a native toolkit allows.

Thanks to everyone who has contributed code and icons:

- [@houko](https://github.com/houko): Kubai Icons for MyGo, the Go port for MyGo native UI, whose generator also builds the NSGo package ([packages/mygo](packages/mygo))
- [@Peek-A-Booo](https://github.com/Peek-A-Booo): the two-tone and line icons for MyGo and NSGo, with the library's motion code ported to Go ([#243](https://github.com/kubai087/kubai-icons/pull/243))
- [@ahonn](https://github.com/ahonn): Kubai Icons for Rust, the `kubai-icons` crate, on which the NSH package is built ([#325](https://github.com/kubai087/kubai-icons/pull/325))
- [@Innei](https://github.com/Innei): `trigger="auto"`, which plays an icon from the button or link around it ([#211](https://github.com/kubai087/kubai-icons/pull/211))
- [@smile-alive](https://github.com/smile-alive): the Svelte and Solid packages, `kubai-icons-svelte` and `kubai-icons-solid` ([#172](https://github.com/kubai087/kubai-icons/pull/172), [#170](https://github.com/kubai087/kubai-icons/pull/170))
- [@yuyinws](https://github.com/yuyinws): search by sketch on the website ([#297](https://github.com/kubai087/kubai-icons/pull/297), merged in [#333](https://github.com/kubai087/kubai-icons/pull/333))
- [@oneo-me](https://github.com/oneo-me): support for NSGo 0.7 and 0.8 ([#267](https://github.com/kubai087/kubai-icons/pull/267), [#404](https://github.com/kubai087/kubai-icons/pull/404))
- [@Visualizeit](https://github.com/Visualizeit): `trigger="auto"` for the options of a list box ([#228](https://github.com/kubai087/kubai-icons/pull/228))
- [@douxc](https://github.com/douxc): the rotation center of two line icons ([#154](https://github.com/kubai087/kubai-icons/pull/154))
- [@GptsApp](https://github.com/GptsApp): finding Chrome on Windows in the skill scripts ([#46](https://github.com/kubai087/kubai-icons/pull/46))
- [@xiaokunshi5-lang](https://github.com/xiaokunshi5-lang): the `vernier-caliper` icon ([#331](https://github.com/kubai087/kubai-icons/pull/331))
- [@hissincn](https://github.com/hissincn): the `file-pdf` icon ([#213](https://github.com/kubai087/kubai-icons/pull/213))
- [@LukiPrince](https://github.com/LukiPrince): the shipping label, cars, car crash, control unit and crash sensor icons ([#61](https://github.com/kubai087/kubai-icons/pull/61), merged in [#62](https://github.com/kubai087/kubai-icons/pull/62))

## License

| Part | License | Summary |
| --- | --- | --- |
| Icons (`icons/`, `badges/`) and the icon packages | [MIT](licenses/LICENSE-ICONS) | Use, change and redistribute them in any project, commercial or not. |
| The style engine (`kubai-icons-style`) | [Kubai Style Engine License](licenses/LICENSE-ENGINE) | Free to use in any product, but not in another icon library or icon tool. |
| The skill | [Kubai Icons License](LICENSE) | Source-available. See below. |
| Website (`site/`, `tools/`, `tests/`, `docs/`) | [All rights reserved](licenses/LICENSE-SITE) | You may read the source and run it to prepare a contribution, but not copy or host it. |

**Credit is welcome, never required.** If Kubai Icons is part of your product, or your own icon set took ideas from it, a link to [icons.kubai.design](https://icons.kubai.design/) is appreciated. A line such as `Icons by Kubai Icons (icons.kubai.design)` is enough.

Under the Kubai Icons License:

- **You own your icons.** Icons you make with the skill belong to you, for any use including commercial, with no credit required.
- **No competing icon libraries.** Do not publish or sell icons made with the skill as a general-purpose icon set, pack or library, paid or free. Icons inside your app or site, work for clients, and an icon set for your own product, brand or design system, published or not, are fine.
- **Ship the engine with them.** You may copy the engine, the gallery, the example icons and the self-check into your own icon set's project, change them, and ship that project within the rule above, as long as the copyright notice at the top of each file stays.
- **Use and share the skill freely.** You may run it for any work, change it for your own use, and share exact, unmodified copies for free.
- **No republishing as another work.** Do not distribute a modified or translated version of the rules (`PROMPT.md`, `SKILL.md`), sell the skill, remove its notices, or present it under another name or as your own work.

[LICENSING.md](LICENSING.md) lists which file falls under which license. See also the [third-party notices](licenses/THIRD-PARTY-NOTICES.txt). The Kubai and Lumno names and logos are not licensed for reuse. The construction comes from the bookmark folder icon in [Lumno](https://github.com/kubai087/lumno-extension).
