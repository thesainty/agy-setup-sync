# Google Flow Skill for Education (`google-flow`)

> **跨 AI Agent（Google Antigravity / Claude Code / OpenAI Codex）通用的 Google Flow 教育教學與敘事短片自動化製作 Skill**  
> Evidence-grounded, cross-agent educational & cinematic video production skill powered by **Google Flow** (Veo 3.1 & Omni 1.2 Flash), optional **[`ffroliva/gflow-cli`](https://github.com/ffroliva/gflow-cli)** CLI/MCP batching, optional **Google AI Studio (Gemini TTS + Lyria BGM)** / **ElevenLabs** audio, multimodal QA gates, and deterministic **FFmpeg** post-production.

- **Version**: `1.0.0`
- **License**: [MIT](LICENSE)
- **Supported Agents**: Google Antigravity (`~/.agents/skills/`), Claude Code (`~/.claude/skills/`), OpenAI Codex (`~/.codex/skills/`)

---

## 目錄 / Table of Contents

1. [專案簡介與核心特色 (Overview & Key Features)](#1-專案簡介與核心特色-overview--key-features)
2. [端到端架構與四道查驗閘門 (Architecture & QA Gates)](#2-端到端架構與四道查驗閘門-architecture--qa-gates)
3. [六大教學與創作影片類型預設 (6 Built-in Genre Presets)](#3-六大教學與創作影片類型預設-6-built-in-genre-presets)
4. [完整安裝與環境設定教學 (Installation & Setup)](#4-完整安裝與環境設定教學-installation--setup)
5. [使用教學：對話指令範本與 CLI 實操 (Usage Guide)](#5-使用教學對話指令範本與-cli-實操-usage-guide)
6. [Google Flow 模型與模式參數矩陣 (Model & Mode Matrix)](#6-google-flow-模型與模式參數矩陣-model--mode-matrix)
7. [專案目錄、腳本與參考文件索引 (Repository Structure)](#7-專案目錄腳本與參考文件索引-repository-structure)
8. [測試、點數安全與驗證邊界 (Testing, Safety & Validation)](#8-測試點數安全與驗證邊界-testing-safety--validation)
9. [致謝與參考出處 (Credits & References)](#9-致謝與參考出處-credits--references)

---

## 1. 專案簡介與核心特色 (Overview & Key Features)

`google-flow` 將 **Google Flow（Veo 3.1 / Omni 1.2 Flash / Nano Banana）** 的生圖與生片能力，結合本地 AI Agent 的劇本企劃、多模態品質把關與確定性 FFmpeg 剪輯引擎，打造出**從一句教學主題或古詩文，到 1080p（`16:9` 橫屏或 `9:16` 直屏）含雙語／直排字幕與三軌混音成片**的端到端工作流。

### 核心亮點

- **腳本先行審核與循環修訂閘門（Script-First Human-in-the-Loop Gate）**
  - 使用者輸入需求後，Agent **不會直接燒點數生片**，而是先解構教學目標、旁白／對話腳本、逐鏡視覺與動作連戲表、字幕文案與預估點數，停下來讓使用者審閱；只要使用者提出修改意見，即進入**循環修正 → 再確認**迴圈，直到使用者明確點頭通過才正式啟動後續配音、生圖與 Google Flow 生片流程。
- **雙執行引擎（Dual-Backend Routing）**
  - **Browser Mode（預設零安裝）**：直接操作使用者已開啟的 `https://flow.google.com/` 分頁，內建「Google 登入＋批次拖圖上傳」人機協作斷點與即時扣點確認（詳見 [references/interface.md](references/interface.md)）。
  - **`gflow-cli` 終端機／MCP 批次引擎（Opt-in 可選）**：完整支援 `i2v`（單首幀優先／同機位首尾幀）、`r2v`（Ingredients 參考圖與 `@Character` 角色實體）、`t2v`、`omni-1.2-flash` 可變秒數（`3–15s`）與 `360p` 低成本預演、`extend` / `chain` / `upscale` / `movie.toml`，並透過 `--max-credits` 在送出前強制保護點數上限（詳見 [references/gflow-cli-optional.md](references/gflow-cli-optional.md)）。
- **六大教學與敘事影片預設（6 Built-in Educational & Creative Genres）**
  - 內建數理概念解說、歷史微紀錄片、雙講者語言情境對話、`9:16` 直屏微課程、實驗步驟示範、以及古詩詞意境片六套參數預設，不再局限於單一題材（詳見 [references/genre-presets.md](references/genre-presets.md)）。
- **四道自動化多模態防呆閘門（4 Multimodal QA Gates）**
  - **先審圖、再花點數生片**：自動檢查分鏡圖是否符合科學／歷史／詩詞時序（例如「夜來風雨聲」絕不允許白天畫面）、跨鏡動作與道具連戲、字幕安全區與無 AI 亂碼字。
  - **先審動態關鍵幀、再合片**：自動抽取每支已生成影片的「起／中／尾」三幀與前後剪接邊界，攔截中途換臉、穿幫或硬切跳接。
  - **語音逐字校驗＋毫秒級自動對齊**：自動聽取 TTS 配音核對漏字／錯字，並將實測語句時間軸寫入 `timeline.json`（含相鄰字幕防撞 clamping），告別手估字幕時間。
- **廣播級 FFmpeg 確定性後製（`scripts/assemble_video.py`）**
  - **防抖動與標準色彩空間**：Lanczos 縮放、強制 TV-range `yuv420p`、靜態圖卡／章節卡 **3× 超取樣無抖動推拉搖移**（`gentle_push` / `gentle_pull` / `pan_left` / `pan_right`），以及下緣生成瑕疵免重抽裁切救援（`crop_bottom_ratio`）。
  - **精緻繁體中文與雙語排版**：優先鎖定 `Noto Serif TC` 粗體（自動遍歷 `.ttc` 字體集並逐字檢驗 `getmask()` 字形覆蓋，杜絕缺字方塊）；支援中英混合自動換行、雙語上下堆疊、講者／步驟標籤、`pill`（圓角半透明底框）／`scrim`（漸層遮罩）／`stroke`（描邊）底襯、`9:16` 手機 UI 底部 22% 安全區、直排中文標點（`︽︾﹁﹂︱`）與異級字距自動防撞，並同步匯出 **`.srt` 與 `.vtt`** 外掛字幕檔。
  - **專業三軌混音與響度標準化**：配音主軌 ＋ BGM 自動無縫循環與 `sidechaincompress` 側鏈閃避（人聲開口自動壓低配樂、停頓自然揚起）＋ Veo 原生環境音（Foley）＋ J/L-cut 音畫錯位剪接（`audio_offset`）＋ **EBU R128 `loudnorm` 響度標準化**（橫屏 `-16 LUFS`／直屏行動端 `-14 LUFS`）。

---

## 2. 端到端架構與四道查驗閘門 (Architecture & QA Gates)

```mermaid
flowchart TD
    Brief["使用者輸入需求指令"] --> Deconstruct["Stage 0 / 0.5: 解構需求、選定類型預設<br/>產出完整腳本、分鏡大綱與點數預估"]
    Deconstruct --> ScriptGate{"使用者確認腳本無誤?"}
    ScriptGate -- "提出修改意見 (循環修正)" --> Deconstruct
    ScriptGate -- "確認通過 (解鎖後續生成)" --> Plan{"題材路由"}
    Plan -- "現代教學 / 紀錄 / 對話 / 實作" --> EduPlan["plan_edu_storyboard.py<br/>跨鏡動作與教具連戲規劃"]
    Plan -- "文言文 / 古詩詞" --> ClassicalPlan["translate_classical_brief.py<br/>白話深譯 + 典故拆解 + 去擺拍連續動作"]
    EduPlan --> Compile["Stage 2: compile_flow_prompts.py<br/>編譯官方 Flow/Veo/Omni 語法 (i2i + motion-only i2v + Audio:)"]
    ClassicalPlan --> Compile
    Compile --> Stills["Stage 3: 生成分鏡圖<br/>(Flow Nano Banana / Agent image-generator)"]
    Stills --> Gate1{"Gate 1: verify_storyboard_semantics.py<br/>語意/時序/人物連戲/安全區查驗"}
    Gate1 -- "未通過 (0 影片點數損耗)" --> Stills
    Gate1 -- "通過" --> FlowExec["Stage 4: Google Flow 影片生成<br/>Browser Mode 或 gflow-cli (--max-credits 保護)"]
    FlowExec --> Gate2{"Gate 2: inspect_media.py --decode<br/>+ verify_video_clips.py 起中尾關鍵幀印證"}
    Gate2 -- "瑕疵可裁切" --> CropRescue["crop_bottom_ratio / trim 局部救援"]
    Gate2 -- "嚴重穿幫" --> FlowExec
    Gate2 -- "通過" --> Gate3["Gate 3: verify_audio_and_align.py<br/>語音逐字校驗 + 毫秒時間軸自動對齊"]
    CropRescue --> Gate3
    Gate3 --> Assemble["Stage 5: assemble_video.py<br/>16:9 / 9:16 合片 + 字幕底襯 + SRT/VTT + R128 混音"]
    Assemble --> Final["Gate 4: 最終 --decode 驗證 + 人工視聽簽核交付"]
```

---

## 3. 六大教學與創作影片類型預設 (6 Built-in Genre Presets)

可隨時執行 `python3 scripts/genre_presets.py --list` 或 `--show <genre>` 查看完整參數：

| 類型 ID (`--genre`) | 適用情境 | 預設畫幅 | 推薦 Flow 模式與模型 | 字幕與版面配置 | 音訊與響度目標 |
| :--- | :--- | :---: | :--- | :--- | :--- |
| **`stem-explainer`** | 數理科學原理、光學／化學機制解說 | `16:9` | `i2v` 單首幀，或同機位變化用 `start_end_frames` | 底部橫排 `pill` 半透明底框＋中英專有名詞雙語堆疊 | 清晰單講者 TTS + 輕柔環境配樂（`-16 LUFS`） |
| **`history-doc`** | 歷史事件、人文地理、人物微紀錄片 | `16:9` | `i2v` 場景 + `r2v` 歷史人物跨鏡一致 | 章節 `title_card`（3× 超取樣緩推）＋底部 `scrim` 漸層字幕 | 沉穩敘事 TTS + 史詩器樂 BGM + J-cut 環境音（`-16 LUFS`） |
| **`language-dialogue`** | 雙人外語會話、情境溝通教學 | `16:9` | `r2v`（`@Character` 雙角色鎖定 + 180° 視線連戲） | 講者名牌（Speaker Badge）＋外語／母語上下雙語 `pill` 字幕 | **Gemini 多講者對話 TTS** + 環境底噪（`-16 LUFS`） |
| **`micro-lesson-vertical`** | 60 秒知識短影音（Shorts / Reels / TikTok） | **`9:16`** | `omni-1.2-flash`（`3–6s` 快節奏，可先跑 `360p` 預演）或 `veo-lite` | **手機 UI 安全區**（底部留空 22%、左右安全邊距）＋醒目換行 `pill` | 活力快節奏 TTS + 節奏感 BGM 閃避（**`-14 LUFS`**） |
| **`howto-lab-demo`** | 生物／理化實驗步驟、手作與軟體實作示範 | `16:9` | `i2v` 45° 實驗台連戲，長動作可用 `extend` | `Step 1..N` 步驟標籤 ＋ 單句精簡操作提示 `pill` | 步驟引導 TTS + L-cut 器材操作原生音效（`-16 LUFS`） |
| **`classical-poetry`** | 古詩詞、文言文意境短片與文學導讀 | `16:9` | 強制先跑 `translate_classical_brief.py` → `veo-lite` 單首幀 | 左右留白區**由右至左直排 `Noto Serif TC` 粗體**＋直排標點 `︽︾︱` | 詩意朗誦 TTS + 古琴／洞簫 Lyria BGM + 自然環境音（`-16 LUFS`） |

---

## 4. 完整安裝與環境設定教學 (Installation & Setup)

### Step 1：下載並安裝 Skill 至你的 AI Agent

```bash
git clone https://github.com/FW1201/google-flow-skill-for-education.git
cd google-flow-skill-for-education

# A. 安裝至 Google Antigravity（或通用 ~/.agents 目錄）
mkdir -p ~/.agents/skills
cp -R . ~/.agents/skills/google-flow

# B. 安裝至 Claude Code
mkdir -p ~/.claude/skills
cp -R . ~/.claude/skills/google-flow

# C. 安裝至 OpenAI Codex
mkdir -p ~/.codex/skills
cp -R . ~/.codex/skills/google-flow
```

> **提示**：安裝或更新完成後，請在 AI Agent 中**新開一個對話視窗**讓 Skill 索引生效。若希望後續透過 `git pull` 即時同步，也可將 `cp -R .` 改為 `ln -s "$(pwd)" ~/.agents/skills/google-flow`（軟連結模式）。

---

### Step 2：安裝本機多媒體與字體必備環境

本 Skill 的本地合片與品質檢核依賴 **FFmpeg**、**Python 3.10+**、**Pillow** 與 **Noto Serif TC（思源宋體繁體）**：

```bash
# macOS (Homebrew)
brew install ffmpeg fontconfig uv
pip3 install Pillow

# Ubuntu / Debian
sudo apt-get update && sudo apt-get install -y ffmpeg fontconfig fonts-noto-cjk python3-pil
```

- **字體建議**：建議安裝 Google Fonts 的 **Noto Serif TC Variable Font**（`NotoSerifTC-VariableFont_wght.ttf`，放入 `~/Library/Fonts/` 或 `~/.local/share/fonts/`）。`scripts/assemble_video.py` 會自動將可變字重切至 **Bold (700)** 並逐字驗證繁體字形覆蓋，確保高對比清晰度與零缺字。

---

### Step 3（可選但強烈推薦）：設定 Google AI Studio 語音、配樂與多模態查驗金鑰

若要啟用 **Gemini TTS（單／雙講者語氣控制配音）**、**Gemini Lyria（純樂器背景配樂）** 與 **4 道多模態自動查驗閘門**：

1. 前往 [Google AI Studio API Keys](https://aistudio.google.com/apikey) 建立一組 `GEMINI_API_KEY`。
2. 儲存在本機受保護目錄（**所有內建腳本皆會自動讀取此路徑，且絕不會被提交至 Git**）：

```bash
mkdir -p ~/.config/google-flow
chmod 700 ~/.config/google-flow
printf 'GEMINI_API_KEY="貼上你的_GEMINI_API_KEY"\n' > ~/.config/google-flow/.env
chmod 600 ~/.config/google-flow/.env
```

---

### Step 4（可選）：安裝 `ffroliva/gflow-cli` 終端機／MCP 批次引擎

若你擁有 Google AI Free / Pro / Ultra 帳號，想讓 Agent 直接從終端機批次驅動 Google Flow 生圖與生片（免去逐鏡手動點擊網頁）：

```bash
# 1. 透過 uv 安裝 gflow-cli 與瀏覽器驅動
uv tool install gflow-cli
uv tool run --from gflow-cli playwright install chromium

# 2. （可選）關閉匿名統計回報
gflow telemetry off

# 3. 執行一次性互動登入（會開啟 Chrome 視窗登入你的 Google 帳號）
gflow auth login --browser chrome

# 4. 首次上傳圖片條款確認（重要：必須由帳號本人親自執行一次，Agent 不得代點！）
gflow auth accept-upload-terms

# 5. 驗證連線與目前點數餘額
gflow auth status
gflow credits user
```

> **安全與非官方工具聲明**：`gflow-cli` 為開源社群專案（MIT License），並非 Google 官方 API。遇到 Google Flow 前端改版時可能暫時失效，此時本 Skill 會自動無縫降級回 **Browser Mode** 繼續完成任務。使用時請務必搭配 `--max-credits` 點數上限保護。

---

## 5. 使用教學：對話指令範本與 CLI 實操 (Usage Guide)

### 方式 A：直接在 Antigravity / Claude Code / Codex 用自然語言呼叫

> **互動確認流程說明**：送出以下任一指令後，Agent 會先**解構你的需求並產出完整腳本與逐鏡大綱（0 點數消耗）**供你審閱；你可以反覆提出修改意見直到滿意，回覆「確認開始生成」後才會啟動後續配音、生圖與 Google Flow 出片流程。

你可以直接把以下任一範本貼給 AI Agent：

1. **數理科學解說（`stem-explainer`）**
   > 請使用 `google-flow` 技能的 `stem-explainer` 預設，幫國中自然課製作一支 30 秒 1080p《光的折射與彩虹成因》教學短片：包含片頭標題卡、稜鏡色散到雨後彩虹的視覺演變、Gemini 男聲配音與輕柔配樂、中英雙語科學圓角底框字幕與 `.srt` 字幕檔，Flow 點數上限 40 點。
2. **雙人英語情境對話（`language-dialogue`）**
   > 請使用 `google-flow` 技能的 `language-dialogue` 預設，製作一支《臺北捷運問路》英語教學影片：鎖定兩位角色外觀一致（`r2v`），使用 Gemini 雙講者配音（Alex 用 `Puck`、Lin 用 `Kore`），加上講者名牌與英中上下雙語字幕，點數上限 40 點。
3. **9:16 直屏短影音微課（`micro-lesson-vertical`）**
   > 請使用 `google-flow` 技能的 `micro-lesson-vertical` 預設（`9:16` `1080×1920`），製作一支 25 秒 Reels 科學短片《為什麼天空是藍色的？》，先跑一鏡 `omni-1.2-flash` `360p` 草稿確認構圖，字幕避開手機底部 22% 按鈕安全區，響度標準化至 `-14 LUFS`。
4. **實驗步驟標準示範（`howto-lab-demo`）**
   > 請使用 `google-flow` 技能的 `howto-lab-demo` 預設，製作《植物葉片氣孔顯微觀察》三步驟實驗示範影片（Step 1 撕取下表皮 → Step 2 45 度蓋玻片防氣泡 → Step 3 顯微鏡視野），確保實驗器材跨鏡連戲並加上步驟標籤。
5. **古詩詞意境短片（`classical-poetry`）**
   > 請使用 `google-flow` 技能的 `classical-poetry` 預設製作王維《山居秋暝》短片：先執行文言文白話深譯與跨鏡連續動作拆解，再編譯成 Veo 3.1 單首幀提示詞，通過分鏡語意與影片關鍵幀查驗後，搭配古琴洞簫 Lyria 配樂與 `Noto Serif TC` 粗體直排字幕輸出 1080p 成片。

---

### 方式 B：終端機 CLI 逐步管線實操

如果你想在腳本或自動化流程中精細控制每一個環節，標準指令鏈如下：

```bash
# 1A. 現代教學題材：自動規劃分鏡與跨鏡連戲計畫
uv run --with "google-genai>=2.33.0" python3 scripts/plan_edu_storyboard.py \
  --genre stem-explainer \
  --title "光的折射與彩虹成因" \
  --brief "解釋白光進入玻璃三稜鏡減速偏折、短波長紫光偏折大於紅光產生色散，以及雨後水滴形成彩虹。" \
  --shots 3 \
  -o work/dramaturgy_plan.json

# （或 1B. 古詩文題材：執行文言文深層白話轉譯與去擺拍動作設計）
uv run --with "google-genai>=2.33.0" python3 scripts/translate_classical_brief.py \
  --title "春曉" --author "唐・孟浩然" --shots 4 \
  --text "春眠不覺曉，處處聞啼鳥。夜來風雨聲，花落知多少。" \
  -o work/dramaturgy_plan.json

# 2. 編譯為 Google Flow / Veo 3.1 官方語法提示詞（分離靜態 i2i 與純動態 i2v + Audio:）
uv run --with "google-genai>=2.33.0" python3 scripts/compile_flow_prompts.py \
  work/dramaturgy_plan.json \
  --genre stem-explainer --aspect 16:9 --flow-model veo-lite --flow-mode i2v --external-audio \
  -o work/compiled_prompts.json

# 3. 生片前查驗分鏡圖語意、時序、人物/教具連戲與安全區（0 影片點數風險）
uv run --with "google-genai>=2.33.0" python3 scripts/verify_storyboard_semantics.py \
  --genre stem-explainer \
  --manifest work/semantic_manifest.json \
  --out-json work/semantic_qa.json

# 4. 透過 gflow-cli 單首幀生成影片並驗證解碼（注意：gflow 預設為 9:16，橫屏務必傳 --aspect 16:9）
gflow video i2v "<flow_i2v_prompt>" \
  -i work/storyboard/shot_01.jpg \
  --aspect 16:9 --model veo-lite --count 1 --max-credits 10 \
  --out-file work/shot_01.mp4 --json
python3 scripts/inspect_media.py work/shot_01.mp4 --decode

# 5. 合片前抽取各支影片「起／中／尾」關鍵幀與剪接點印證
uv run --with "google-genai>=2.33.0" python3 scripts/verify_video_clips.py \
  --manifest work/clip_qa_manifest.json \
  --out-json work/clip_qa_report.json

# 6. 生成 Gemini TTS 配音（支援語氣/語速/情緒，或 --speakers 多講者）與 Lyria 純樂器 BGM
uv run --with "google-genai>=2.33.0" python3 scripts/generate_gemini_tts.py \
  --text-file work/script.txt \
  --model gemini-2.5-pro-preview-tts --voice Charon \
  --tone "清晰溫暖的自然科教師解說" --pacing "從容穩健，句間停頓1秒" \
  -o work/narration.wav

uv run --with "google-genai>=2.33.0" python3 scripts/generate_gemini_bgm.py \
  --prompt "Purely instrumental gentle marimba and warm ambient synth pad, curious science discovery mood, 76 BPM, no vocals, no lyrics" \
  --image work/storyboard/shot_01.jpg \
  --model lyria-3-clip-preview \
  -o work/bgm.mp3

# 7. 語音逐字正確性查驗＋自動寫入毫秒級防撞字幕時間軸
uv run --with "google-genai>=2.33.0" python3 scripts/verify_audio_and_align.py \
  --genre stem-explainer \
  --audio work/narration.wav \
  --lines "第一句台詞" "第二句台詞" "第三句台詞" \
  --update-timeline work/timeline.json \
  --out-json work/audio_qa.json

# 8. 執行確定性 FFmpeg 1080p 合片（同步輸出 .srt 與 .vtt）並進行最終解碼驗證
python3 scripts/assemble_video.py work/timeline.json \
  -o work/final_1080p.mp4 \
  --export-srt work/final_1080p.srt \
  --export-vtt work/final_1080p.vtt
python3 scripts/inspect_media.py work/final_1080p.mp4 --decode
```

---

## 6. Google Flow 模型與模式參數矩陣 (Model & Mode Matrix)

> 實際可用模型與扣點會依帳號等級（Free / Plus / Pro / Ultra）與地區動態調整，送出前務必以即時畫面報價或 `--max-credits` 為準。

| 模型代號 (`gflow`) | 支援秒數 (`--duration`) | 解析度 (`--resolution`) | `r2v` 參考圖上限 | 最佳定位與注意事項 |
| :--- | :--- | :--- | :---: | :--- |
| **`veo-lite`**（預設主力） | `4 / 6 / 8`（或預設 `8s`） | 固定 720p（**勿傳 `--resolution`**，否則 exit 11） | 最多 **3 張** | 性價比最高，適合絕大多數單首幀 `i2v` 與雙角色 `r2v` 量產。 |
| **`veo-fast`** | `4 / 6 / 8`（或預設 `8s`） | 固定 720p（勿傳 `--resolution`） | 最多 **3 張** | 動態複雜度較高時的進階選擇。 |
| **`veo-quality`** | `4 / 6 / 8`（或預設 `8s`） | 固定 720p（勿傳 `--resolution`） | **不支援 `r2v`** | 單鏡最高畫質，點數消耗高，僅建議用於關鍵主視覺鏡頭。 |
| **`omni-1.2-flash`** | **`3–15s` 逐秒可調**（含 `--end-frame` 時上限 `10s`） | 支援 **`360p`（草稿預演）** 與 `720p` | 最多 **7 張** | 適合 `9:16` 快節奏短片、多物件參考與低成本 `360p` 走位預演。 |

- **單首幀優先原則**：跨景別切換時，優先只填開始幀（`-i`）、留空結束幀（不傳 `-e`）；首尾幀（`-i` + `-e`）僅用於**同機位固定鏡頭**的狀態演變（如光學色散、化學反應前後）。
- **1080p 無損升級技巧**：可先用 `gflow video upscale <media_id> --scale 1080p` 取得 Flow 原生增強 1080p（注意：`--scale 4k` 會額外扣點），再送入 `assemble_video.py`。

---

## 7. 專案目錄、腳本與參考文件索引 (Repository Structure)

```text
google-flow-skill/
├── SKILL.md                              # Agent 核心入口與工作流路由規則
├── README.md                             # 完整介紹、安裝與使用手冊（本文件）
├── LICENSE                               # MIT 開源授權條款
├── .gitignore                            # 排除私密金鑰 (.env)、__pycache__ 與本地影音產物
├── agents/
│   └── openai.yaml                       # OpenAI Codex / Agent 顯示設定檔
├── scripts/                              # 12 支確定性工具與自動化查驗腳本
│   ├── genre_presets.py                  # 六大教學影片類型預設查詢與匯出
│   ├── plan_edu_storyboard.py            # 通用教學分鏡與跨鏡連戲規劃器
│   ├── translate_classical_brief.py      # 文言文白話深譯、典故拆解與去擺拍連續動作規劃
│   ├── compile_flow_prompts.py           # 官方 Flow / Veo 3.1 / Omni 提示詞語法編譯器
│   ├── verify_storyboard_semantics.py    # [Gate 1] 生片前分鏡語意、連戲與安全區查驗
│   ├── verify_video_clips.py             # [Gate 2] 合片前動態關鍵幀（起中尾）與剪接邊界查驗
│   ├── generate_gemini_tts.py            # Gemini 單講者／多講者配音生成（支援語氣/語速/情緒）
│   ├── generate_gemini_bgm.py            # Gemini Lyria 3 / 3.5 純樂器配樂生成（支援圖片定調）
│   ├── verify_audio_and_align.py         # [Gate 3] 語音逐字查驗與毫秒級防撞時間軸自動對齊
│   ├── assemble_video.py                 # 廣播級 16:9 / 9:16 FFmpeg 合片、字幕渲染與 R128 混音
│   ├── inspect_media.py                  # [Gate 4] ffprobe 媒體規格、SHA-256 與完整 --decode 檢核
│   └── test_assemble_video.py            # 離線全功能合成單元測試套件（零網路、零點數消耗）
├── references/                           # 13 份模組化深度參考規範（按需載入，不佔用多餘 Context）
│   ├── genre-presets.md                  # 六大教學影片類型詳細規格
│   ├── short-film-pipeline.md            # 端到端五階段導演級流水線
│   ├── flow-prompt-grammar.md            # Google Flow / Veo 3.1 官方六段式提示詞與 Audio: 語法
│   ├── gflow-cli-optional.md             # gflow-cli 安裝、參數矩陣、movie.toml 與降級機制
│   ├── gemini-audio-optional.md          # Google AI Studio TTS / 多講者對話 / Lyria BGM 指南
│   ├── elevenlabs-optional.md            # 可選 ElevenLabs 配音與發音控制指南
│   ├── interface.md                      # Google Flow 網頁介面操作地圖
│   ├── continuity.md                     # 角色、教具、180 度對話視線與跨鏡連戲帳本
│   ├── platform-workflow.md              # Flow 原生 vs 本地 Agent 後製分工邊界與 12 大模組
│   ├── production-handoff.md             # 多幕長片、發音抽測、局部重修與字幕交付規範
│   ├── assets-and-tools.md               # Flow 角色、場景、收藏庫與自訂工具指南
│   ├── browser-recovery.md               # 瀏覽器連線恢復、下載逾時與專案 ZIP 救援
│   └── validation.md                     # 實證測試紀錄、六大類型實測數據與未驗證邊界揭露
└── evidence/                             # 早期基準測試去敏縮圖證據
```

---

## 8. 測試、點數安全與驗證邊界 (Testing, Safety & Validation)

### 執行離線自動化單元測試

修改任何腳本後，可於零網路、零 API 點數環境下執行完整合成測試套件（涵蓋 `16:9` 與 `9:16` 合片、TV-range `yuv420p`、直排異級字距、下緣裁切救援、J/L-cut、BGM 循環、R128 響度、`.srt`/`.vtt` 匯出與 CLI 參數防護）：

```bash
PYTHONDONTWRITEBYTECODE=1 python3 scripts/test_assemble_video.py
```

### 隱私、點數安全與誠實揭露原則

1. **零私密資料入庫**：請勿將個人 Google 帳號信箱、Flow 專案 UUID、瀏覽器 Cookie Profile、`GEMINI_API_KEY` 或生成的客戶媒體檔提交至公開 Git 倉庫。
2. **嚴格點數守門員**：批次執行前請務必確認額度並加上 `--max-credits`；分鏡階段務必先跑過 `verify_storyboard_semantics.py`，把時序與連戲問題在「零影片點數」的靜態圖階段解決。
3. **驗證邊界誠實揭露**：`inspect_media.py --decode` 保證影音容器與串流可完整解碼，Gemini 多模態查驗閘門可有效攔截明顯的語意時序錯誤、缺漏字與畫面穿幫；但**破音字細微聲調自然度、配樂閃避聽感與最終教學美感，仍須由創作者本人進行最後一次播放視聽簽核**。完整實測紀錄請參閱 [references/validation.md](references/validation.md)。

---

## 9. 致謝與參考出處 (Credits & References)

**Google Flow Skill for Education** 在設計與整合過程中參考並致謝以下開源專案、官方文件與社群實戰經驗：

1. **[`ffroliva/gflow-cli`](https://github.com/ffroliva/gflow-cli)（Google Flow CLI & MCP Server，MIT License）**
   - 本專案之可選終端機／MCP 批次自動化執行層（[references/gflow-cli-optional.md](references/gflow-cli-optional.md)）參考並對接自 `ffroliva/gflow-cli`。特別致謝該專案在非官方 Google Flow CLI 指令設計、模型與模式能力探測（`i2v`、`r2v`、`omni-1.2-flash`、`character`、`extend`、`upscale`、`movie.toml`）、本人授權上傳條款防護（`accept-upload-terms`）與送件前點數保護（`--max-credits`）上的開源貢獻。
2. **Google 官方技術文件（Google Flow & Google AI Studio / Gemini API）**
   - [Google Flow (`flow.google.com`)](https://flow.google.com/) 與 [Google Flow Help Center](https://support.google.com/flow/)：場景編排、首尾幀、Ingredients（素材參考）與角色一致性規範。
   - [Google AI Studio & `google-genai` SDK](https://ai.google.dev/)：Veo 3.1 官方六段式鏡頭與 `Audio:` Foley 提示詞指南、Gemini TTS（單講者語氣控制與 `MultiSpeakerVoiceConfig` 雙講者對話）以及 Gemini Lyria 3 / 3.5 Interactions API 音樂生成規格。
3. **社群工作流實戰啟發**
   - 參考圖图 Elle（[`@Elleelledu`](https://x.com/Elleelledu/status/2131765441995719160)）分享之 Antigravity × Google Flow「聲音先決（Audio-First）」短片節奏控制、單首幀防變形實測經驗，以及本機 FFmpeg 側鏈閃避（`sidechaincompress`）後製思路，並於本專案進一步擴展為跨學科六大教育影片類型與四道多模態自動化查驗閘門。
