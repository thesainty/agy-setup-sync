# HTML/CSS Pixel-Art Overlay Template (`pixel-bible-carousel`)

Use this pattern to render crisp, typo-free pixel speech bubbles, gold pixel sparkles, and all-caps English devotional boxes over text-free Nano Banana 16-bit pixel art, then screenshot each slide at `1080×1920` (`9:16`) or `1080×1350` (`4:5`).

---

## Design Tokens
- **Parchment Cream Fill:** `#F4ECD2`
- **Espresso Pixel Outline & Text:** `#3B2618`
- **Gold Sparkle Accent:** `#F2C94C`
- **Safe Zone (`9:16` `1080×1920`):**
  - Top margin: `180px` (clears TikTok top search/following bar)
  - Bottom margin: `400px` (clears TikTok caption, hashtags & audio bar)
  - Right margin: `130px` (clears TikTok like/comment/save/share icons)
  - Left margin: `64px`

---

## CSS Pixel-Stepped Bubble & Devotional Box

```css
:root {
  --cream: #f4ecd2;
  --ink: #3b2618;
  --gold: #f2c94c;
}

.slide {
  position: relative;
  width: 1080px;
  height: 1920px; /* or 1350px for 4:5 */
  overflow: hidden;
  background: var(--cream);
}

.slide-bg {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  object-fit: cover;
  image-rendering: pixelated;
}

/* Crisp 8-bit / 16-bit stepped pixel border (no blurry anti-aliased corners) */
.pixel-box {
  background: var(--cream);
  color: var(--ink);
  border: 6px solid var(--ink);
  box-shadow:
    0 -6px 0 -3px var(--cream),
    0 6px 0 -3px var(--cream),
    -6px 0 0 -3px var(--cream),
    6px 0 0 -3px var(--cream),
    0 10px 24px rgba(59, 38, 24, 0.22);
  padding: 24px 28px;
}

/* Taglish Comic Speech Bubble */
.speech-bubble {
  position: absolute;
  max-width: 540px;
  font-family: "Silkscreen", "Courier New", monospace;
  font-size: 30px;
  line-height: 1.38;
  letter-spacing: 0.01em;
}

/* All-Caps English Devotional Quote Box (bottom safe-zone anchored) */
.devotional-box {
  position: absolute;
  bottom: 410px; /* Safe above TikTok caption overlay */
  right: 135px;  /* Safe left of TikTok icon column */
  left: 64px;
  font-family: "Fredoka", "Trebuchet MS", sans-serif;
  font-size: 26px;
  font-weight: 700;
  line-height: 1.38;
  letter-spacing: 0.04em;
  text-transform: uppercase;
  text-align: center;
}

/* Slide 1 Hero Title */
.cover-title {
  font-family: "Playfair Display", Georgia, serif;
  font-size: 104px;
  font-weight: 900;
  line-height: 1.05;
  color: var(--ink);
  text-align: center;
}

/* Subtle Slide 1 Watermark */
.watermark {
  position: absolute;
  bottom: 410px;
  right: 135px;
  font-family: "Silkscreen", monospace;
  font-size: 24px;
  color: rgba(59, 38, 24, 0.78);
}
```

---

## Export Command (Headless Chrome)
```powershell
& "C:\Program Files\Google\Chrome\Application\chrome.exe" `
  --headless=new --disable-gpu --window-size=1080,1920 `
  --screenshot="slide01.png" "file:///C:/path/to/slide01.html"
```
