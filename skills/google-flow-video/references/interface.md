# Flow interface map

Observed on 2026-09-30 in a signed-in Chrome session. Recheck every control before use.

## Project home

The Flow home page at `https://flow.google.com/` shows existing projects and **新專案**. A project has editable title, search, filter/sort, media grid, and navigation for **所有媒體**, **角色**, **場景**, **工具**, and **垃圾桶**. **新增媒體選單** exposed **上傳**, **新收藏**, **建立角色**, and **新場景**. Do not assume clicking a destructive menu item is needed for creation.

## Composer

The project composer asks **你想製作什麼內容？** and offers **在提示詞輸入框新增素材**, an **Agent / 代理指令** mode, **設定**, and **開始生成**. The asset picker offered categories **全部**, **圖像**, **影片**, **語音**, **角色**, **虛擬化身**, and **上傳的項目**, plus project selection, search, sort, and **上傳媒體檔案**. A project can have work sessions and session history.

### Direct generation & current model matrix (tested navigation + 0.117.0 observations)

Toggle Agent off, then open **設定觸發條件**. The panel exposes image/video mode, ratio (`16:9` or `9:16` for video; `16:9`, `9:16`, `1:1`, `4:3`, `3:4` for images), model and output count (`1–4`). In video mode it offers **影格** (single start frame **開始**, or same-camera start+end frames **開始 + 結束**) and **素材** (Reference-to-Video / Ingredients + saved `@Character` entities):

- **Veo 3.1 Lite / Lite Low-Priority / Fast**: 8 s default (`4`/`6`/`8` s where exposed), `1280×720` base download (credit-free `1080p` upscale available in download/upscale menu; `4K` upscale requires paid Ultra credits). Supports **影格** (`i2v` single start-frame or same-camera start+end frames) and **素材** (`r2v` up to **3** reference images / `@Character` tags). Do not pass an explicit resolution selector on Veo models.
- **Veo 3.1 Quality**: 8 s `1280×720` base download (~100 credits in tested account). Supports `t2v` and **影格** (`i2v`), **not** `r2v` (**素材** unsupported).
- **Omni 1.2 Flash** (superseding Omni 1.1 Flash `4/6/8/10` s): supports variable **`3–15` s** duration in 1-second steps (**capped at `<= 10` s** when an end frame **結束** is set), explicit `360p` (fast draft blocking) or `720p` resolution, **素材** (`r2v` up to **7** reference images), and single-clip video-to-video **Edit** (`0–5` reference images).
- **Extend & Upscale**: clips on `https://flow.google.com/` can be extended (`3–10` s continuation carrying motion/audio momentum; trim ~1 s internal seams if multi-segment runs occur) and exported at `720p` original, credit-free `1080p` enhanced Full HD, `270p` GIF, or billed `4K`.
- **No separate `--negative-prompt` or `--seed` controls**: Google Flow exposes neither a negative-prompt box nor a deterministic seed field. Express exclusions inline through clean positive framing + `Audio: ...; no dialogue, no speech, no background music`, and achieve repeatability through start-frame (`開始`), `--ref` ingredients, and saved **角色** (`@Name`) entities.

For a starting-image video, set **影片 → 影格**, click **開始**, choose an existing project image (leave **結束** empty whenever adjacent shots change camera angle; populate **結束** only for same-camera optical/diagram/state progressions), enter the motion prompt and confirm model, ratio (`16:9` or `9:16`), x1 and live quoted cost. The tested starting frame was cleared from the composer after submission, so add it again for the next comparison. **素材** is a distinct mode; do not assume a selected start frame persists when switching modes.

The tested image configuration Nano Banana 2, 16:9, x1 displayed 0 credits, generated one image and allowed original-size download. The input was an observed contenteditable ProseMirror div, not an accessibility textbox; see browser-recovery.md.

## Agent settings

The observed settings contained **生成前需確認** with **一律** and **永不**. The UI explicitly said **永不** allows the agent to generate media automatically and deduct credits. Image defaults had aspect ratios 16:9, 4:3, 1:1, 3:4, 9:16 and output count 1–4. Video defaults had 16:9 or 9:16 and count 1–4. Observed image model choices were Nano Banana Pro, Nano Banana 2, and Nano Banana 2 Lite. Observed video choices were Omni 1.1 Flash and Veo 3.1 Lite/Fast/Quality. These names and availability are account/version dependent; choose from live UI, never from this list alone.

## Custom tools

The **工具** page had **我的工具**, **社群**, and **範本**, with **新建**. The create-tool page accepted a natural language tool description and displayed starter ideas for time stretching, voiceover, and image filters. It stated tool creation currently required no credits. Check the live cost before creating; do not infer that running a created tool is free. Distinguish a created tool from media generated with that tool.

## Quality gates

For images, inspect subject, composition, legibility, exact Chinese text, ratio, and artifact size. For video, inspect duration, motion continuity, reference consistency, audio/dialogue/subtitles, and ending. For custom tools, inspect the generated UI and run a representative input before calling it usable. Report whether verification was visual in Flow, local after download, or both.

For actual coverage and untested gates, see [validation.md](validation.md).
