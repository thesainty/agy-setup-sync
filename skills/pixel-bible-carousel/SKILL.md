---
name: pixel-bible-carousel
description: Use when creating a cozy 16-bit retro pixel-art Christian / Bible reflection photo carousel for TikTok, Instagram, or Facebook (e.g., @teamjesus.ph / Puhon style) with bilingual Taglish comic dialogue, all-caps English devotional quote boxes, and a matching dual-audience caption.
---

# Pixel-Art Bible Reflection Carousel (`@teamjesus.ph` / Puhon Style)

Reusable production workflow for creating high-save, high-share **5-slide cozy 16-bit retro pixel-art Bible carousels** — combining **100% text-free Nano Banana pixel art** with **programmatically rendered pixel speech bubbles, sparkles, and English devotional boxes** (zero AI typos, locked typography, and TikTok safe-zone compliance).

---

## 1. Format & Aspect Ratio Decision

Confirm with the user (default to `9:16` for TikTok-first):
- **`9:16` Vertical (`1080×1920`) — Recommended for TikTok Photo Mode:** Full-screen immersion (no black bars) and clean room to keep all bubbles + devotional boxes inside the safe zone (`top ≥ 180px`, `bottom ≥ 390px`, `right ≥ 120px` clear of like/save icons).
- **`4:5` Portrait (`1080×1350`) — Best for IG + FB + TikTok Cross-Posting:** Avoids IG/FB feed cropping while staying tall on TikTok.
- **`1:1` Square (`1080×1080`) — Legacy:** Only use if explicitly requested; keep bottom devotional box raised above `bottom: 200px`.

---

## 2. Story Structure & Bilingual Dual-Layer Formula (5 Slides)

Every carousel uses **two simultaneous layers** so each slide is both a relatable Filipino story *and* a standalone saveable quote card:
- **Layer 1 — Speech/Thought Bubbles (Taglish):** Conversational, low-drama, everyday Pinoy reality (student *baon*, commute, work fatigue, family).
- **Layer 2 — Devotional Box (All-Caps English):** 4–6 short lines of warm, universal spiritual truth inside a cream pixel-bordered box.

### The 5-Slide Narrative Arc
1. **Slide 1 — Cover / Scripture Promise:**
   - Solid warm parchment cream canvas (`#F4ECD2`) with subtle woven canvas micro-grid.
   - Top pixel thought bubble with the **exact verified Bible verse** + citation (double-check spelling & punctuation!).
   - Bold 2–3 word pixel-serif title centered below, flanked by two gold 4-point pixel sparkles (`✦ God Will Provide ✦`).
   - Cozy symbolic 16-bit pixel object at the bottom (e.g., bread loaves, lantern, umbrella, seedling).
   - Subtle `@teamJesus.ph` watermark bottom-right (only on Slide 1).
2. **Slide 2 — The Quiet Struggle:** Everyday relatable lack or quiet endurance (*"ayos lang, sanay na"*). Daytime / cool muted lighting.
3. **Slide 3 — The Human Instrument:** A friend, family member, or stranger shows simple kindness as God's answered prayer.
4. **Slide 4 — Quiet Gratitude (Vertical Moment with God):** Solo prayer or quiet pause (*"hindi man sobra, pero sapat"*).
5. **Slide 5 — Golden-Hour Resolution & Hope:** Lighting shifts to **warm golden-amber sunset**. Characters walk/smile together with a comforting reassurance (*"kapit lang kay Lord"* / *"You are not forgotten."*). **No hard-sell CTA on Slide 5** so viewers save and repost naturally.

---

## 3. Art Direction & Text-Free Keyframes (Nano Banana)

Lock a **Pixel Art Consistency Bible** before generating:
- **Style:** Cozy 16-bit retro pixel art (*Stardew Valley* / classic SNES RPG cutscene aesthetic), soft low-saturation earthy palette (parchment cream `#F4ECD2`, dark espresso-brown outlines `#3B2618`, olive/sage greens, warm wood browns, soft sky blue → golden-amber sunset on Slide 5), subtle woven canvas texture.
- **Strictly NO TEXT in Nano Banana prompts:** Never let the image model bake text into speech bubbles or verses (avoids typos like `Phillippians 4,19` or font shifts). Always prompt: *"Strictly NO text, NO speech bubbles, NO letters, NO watermarks. Leave clean sky/background headroom in the upper 35% and quiet breathing room in the lower 25% for text overlays."*
- **Consistency Workflow:**
  1. Generate **Slide 2** first as the **Master Character & Setting Reference** (inspect with `read_file`).
  2. Generate **Slide 1** (symbolic pixel object on solid `#F4ECD2` parchment) + **Slides 3, 4, 5** in parallel, passing the exact file path of Slide 2 into Slides 3–5 so both characters' hair, clothes, and campus/neighborhood setting stay identical.

---

## 4. Crisp Programmatic Typesetting & Export (Zero Typos!)

See [references/slide-template.md](references/slide-template.md) for the exact HTML/CSS pixel-bubble & devotional-box overlay template.

1. Build a self-contained HTML page rendering all 5 slides at exact target dimensions (`1080×1920` or `1080×1350`) with:
   - Crisp pixel-stepped borders (`box-shadow` pixel corners in `#3B2618` on `#F4ECD2` cream fill).
   - Consistent retro pixel/bitmap font (e.g., `Silkscreen` / `Press Start 2P` / `VT323` or clean pixel sans) for bubbles, bold pixel serif for Slide 1 title, and crisp uppercase hand-lettered/comic sans for all devotional boxes.
   - Strict safe-zone placement (`top >= 180px`, `bottom >= 390px`, `right >= 120px` on `9:16`).
2. Capture each slide cleanly to PNG (`slide01.png` … `slide05.png`) via headless Chrome (`chrome.exe --headless --screenshot` or Playwright/Puppeteer at `deviceScaleFactor: 1`).
3. **Visual QA:** Inspect all 5 exported PNGs with `read_file` to verify zero spelling errors, zero overlap over character faces, crisp contrast, and clean safe-zone margins.

---

## 5. High-Save TikTok Caption & Audio Pairing

Deliver a ready-to-paste caption following the proven `@teamjesus.ph` structure:
1. **Line 1:** Full Bible verse + citation + 💛
2. **Body:** Short warm Tagalog/Taglish mini-devotional retelling the two characters' story.
3. **Dual-Audience Mirror Hook:** Speak directly to *both* roles (*"Kung ikaw ay si [Character A] ngayon… At kung ikaw naman si [Character B]…"*).
4. **Reassurance + Soft CTA:** One warm closing promise + `📲 Follow @teamJesus.ph for more inspiring pixel-art Bible reflections.`
5. **Hashtags:** 10–13 targeted Pinoy + faith + verse hashtags (`#TeamJesusPH #FilipinoFaith #BibleVerse #ChristianTikTok #DailyGospel #FaithStory #TiwalaLang ...`).
6. **Audio Tip:** Pair with a gentle acoustic/worship instrumental or soft Christian lo-fi track on TikTok Photo Mode.
