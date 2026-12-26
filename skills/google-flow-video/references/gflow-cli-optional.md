# Optional `gflow-cli` CLI & MCP Backend

> **Upstream Attribution**: This optional CLI/MCP integration references and interoperates with **[`ffroliva/gflow-cli`](https://github.com/ffroliva/gflow-cli)** (open-source MIT License by `ffroliva`). All CLI command flags, `--max-credits` safety guards, and `accept-upload-terms` account-owner consent rules below are grounded in `gflow-cli` (`v0.117.0+`).

Use this reference only when the user installs and requests the open-source `ffroliva/gflow-cli` tool (`https://github.com/ffroliva/gflow-cli`) for terminal or MCP batch automation of Google Flow. Browser Mode ([interface.md](interface.md)) remains the default, zero-install path.

## Risk & Boundary Notice

- **Unofficial community tool (MIT)**: `gflow-cli` is not affiliated with Google. Because Google Flow has no public developer API, `gflow-cli` drives a persistent local Playwright Chromium profile tied to the user's Google session and Pro/Ultra/Free Flow credits.
- **UI drift & ToS risk**: Flow web updates or anti-bot checks can break `gflow-cli` without notice, and aggressive scripted automation carries consumer-account ToS risk. Always enforce an explicit credit ceiling (`--max-credits`), paced submissions (built-in jitter), and fail-loud behavior—never loop retries blindly.
- **No credential leakage**: keep Playwright profile directories, cookies, session tokens, account emails, and private project UUIDs strictly outside this skill and any Git repository.

## Dual-Backend Routing

| Situation | Route |
| --- | --- |
| `gflow` is not installed, or user wants visual UI inspection / 1–2 interactive shots | Use Browser Mode ([interface.md](interface.md)) |
| `gflow` is installed, authenticated, and user explicitly requests CLI/MCP batch runs | Use `gflow-cli` with explicit `--max-credits` cap and verified `--aspect` |
| `gflow` hits auth expiry, CAPTCHA, selector drift, or unexpected credit/host mismatch | Stop immediately, preserve prepared prompts/manifest, and fall back to Browser Mode ([browser-recovery.md](browser-recovery.md)) |

## Setup & Verification

```bash
which gflow || echo "gflow not installed"

# One-time installation (only with user consent):
uv tool install gflow-cli
uv tool run --from gflow-cli playwright install chromium
gflow telemetry off              # optional: disable weekly aggregate telemetry
gflow auth login --browser chrome
gflow auth accept-upload-terms   # ACCOUNT OWNER ONLY — never run by an agent on their behalf
gflow auth status
gflow credits user
gflow models
gflow capabilities
```

Optional MCP registration (stdio or HTTP):

```bash
gflow mcp --help
gflow serve --help
```

## Model & Parameter Matrix (Observed in `gflow-cli 0.117.0`)

Always verify against live `gflow models` and subcommand `--help`:

### Image Models (`gflow image t2i` / `i2i`)
- `nano2` (`Nano Banana 2.1`, default, up to **10** reference images)
- `nano-pro` (`Nano Banana Pro`, up to **10** reference images)
- `nano2-lite` (`Nano Banana 2 Lite`, up to **3** reference images)
- `nano3` (`Nano Banana 3`, up to **14** reference images)
- Supported `--aspect`: `16:9`, `9:16` (CLI default!), `1:1`, `4:3`, `3:4`. Image generations consume daily per-model Nano Banana image quotas rather than Veo video credits; verify live UI rules.
- **`--out-file` extension note**: Flow's FIFE CDN delivers generated stills as JPEG; if you pass `--out-file shot_01.png`, `gflow-cli` automatically writes `shot_01.jpg` (`images[0].local_path`). Always use `.jpg` extensions for `--out-file` on `gflow image t2i` / `i2i` (or read `local_path` from `--json`).

### Video Models (`gflow video i2v` / `r2v` / `t2v` / `edit` / `extend`)

| CLI Alias | Flow Family | `r2v` Ref Cap | Supported `--duration` | `--resolution` Flag | Notes |
| --- | --- | --- | --- | --- | --- |
| `veo-lite` | Veo 3.1 Lite | 3 | `8` default (`4`/`6`/`8` cohort-dependent) | **Omit** (passing `--resolution` exits `11`) | Best cost/quality baseline (typically 10 credits/clip) |
| `veo-lite-lp` | Veo 3.1 Lite Low-Priority | 3 | `8` default | **Omit** | Relaxed queue priority where available |
| `veo-fast` | Veo 3.1 Fast | 3 | `8` default (`4`/`6`/`8`) | **Omit** | Check `gflow models` retirement notice |
| `veo-quality` | Veo 3.1 Quality | **0** (no `r2v`) | `8` default | **Omit** | Highest cost; supports `t2v` and `i2v` only |
| `omni-1.2-flash` (`omni-1.2`) | Omni 1.2 Flash | **7** | **`3..15` by 1s** (`<=10s` with `--end-frame`) | `360p` or `720p` | Ideal for variable-duration `9:16` micro-lessons, `360p` draft blocking, & `video edit` |
| `omni-flash` | Omni 1.1 Flash | 7 | `4`, `6`, `8`, `10` | `360p` or `720p` | Legacy Omni; prefer `omni-1.2-flash` |

> **Critical `--aspect` & unsupported-flag rules**:
> - `gflow video` and `gflow image` subcommands default `--aspect` to **`9:16`**. Always pass `--aspect 16:9` or `--aspect 9:16` explicitly!
> - Neither Google Flow nor `gflow-cli 0.117.0` supports **`--negative-prompt`** or **`--seed`**. Never invent those flags; encode visual/audio exclusions inline (plus `Audio: ...; no dialogue, no speech, no background music`) and lock visual repeatability via start frames (`-i`), ingredients (`--ref`), and Character entities (`--reference-entity` / `@Name`).

## Core Generation Modes

### 1. Single Start-Frame `i2v` (Default) & Start+End Frame `i2v`
```bash
# Default: single start-frame (-i only, omit -e) prevents angle-change morph warping
gflow video i2v "<motion-only Veo prompt>" \
  -i storyboard/shot_01.jpg \
  --aspect 16:9 --model veo-lite --count 1 --max-credits 10 \
  --project "<PROJECT_ID>" --out-file shot_01.mp4 --json

# Same-camera state interpolation (Start + End frames: e.g. STEM prism dark -> rainbow dispersed):
gflow video i2v "<smooth state transition prompt>" \
  -i storyboard/shot_02_start.jpg -e storyboard/shot_02_end.jpg \
  --aspect 16:9 --model veo-lite --count 1 --max-credits 10 \
  --project "<PROJECT_ID>" --out-file shot_02.mp4 --json
```

### 2. Reference-to-Video (`r2v` / Ingredients) & Character Entities
Create reusable Character entities from local portraits at **zero video credits and zero image quota**:
```bash
gflow character create \
  --project "<PROJECT_ID>" \
  --name "Alex" \
  --image refs/alex_portrait.jpg \
  --voice Puck \
  --personality "Friendly student traveler asking directions in Taipei" \
  --json

# Condition r2v on 1–3 local --ref ingredients (up to 7 on omni-1.2-flash) and/or saved Character entities (--reference-entity <UUID> + inline @Name):
gflow video r2v "Medium two-shot in Taipei MRT concourse: @Alex asks @Lin for directions, subtle handheld camera. Audio: quiet station ambience; no dialogue, no speech, no background music." \
  --ref refs/alex_portrait.jpg --ref refs/lin_portrait.jpg \
  --reference-entity "<ALEX_CHARACTER_UUID>" --reference-entity "<LIN_CHARACTER_UUID>" \
  --aspect 16:9 --model veo-lite --count 1 --max-credits 10 \
  --project "<PROJECT_ID>" --out-file dialogue_01.mp4 --json
```

### 3. Variable-Duration `9:16` & `360p` Draft-Blocking Pre-Vis (`omni-1.2-flash`)
Before spending full credits on complex blocking, test timing and motion with `omni-1.2-flash` at `360p` or exact short durations (`3–15 s`):
```bash
# Fast low-res blocking test (360p, 4 seconds):
gflow video i2v "<motion prompt>" \
  -i storyboard/shot_01_9x16.jpg \
  --aspect 9:16 --model omni-1.2-flash --duration 4 --resolution 360p \
  --max-credits 12 --project "<PROJECT_ID>" --out-file draft_01.mp4 --json

# Production 720p variable-duration 9:16 shot (5 seconds):
gflow video i2v "<motion prompt>" \
  -i storyboard/shot_01_9x16.jpg \
  --aspect 9:16 --model omni-1.2-flash --duration 5 --resolution 720p \
  --max-credits 15 --project "<PROJECT_ID>" --out-file shot_01.mp4 --json
```

### 4. `gflow video chain` vs. `gflow video extend` Comparison

| Dimension | `gflow video chain` | `gflow video extend` |
| --- | --- | --- |
| **Mechanism** | Extracts the final still frame of Shot `N` locally and submits Shot `N+1` as a fresh `i2v` job | Server-side continuation seeded from the end of an existing clip UUID or local `.mp4` (carries motion + native audio momentum) |
| **Best use case** | Multi-shot narratives where framing/camera motion resets cleanly from an inspected keyframe, or where you want to inspect/edit intermediate stills | Extending one continuous physical motion (e.g., camera keeps drifting over a valley, wave recedes) by `3–10 s` on `flow.google.com` |
| **Host & seam caveats** | Works anywhere `i2v` works; mild texture accumulation across >4 chained generations | On `flow.google.com`, drives 1 segment per call (`--duration 3..10`, up to 3 `--ref` images, `--max-credits` enforced). Multi-segment labs runs carry ~7s motion in an 8s container, leaving a ~1s frozen/silent internal seam—trim seams in `assemble_video.py`! |

### 5. `gflow video upscale` & `gflow video edit`
```bash
# Export platform-enhanced 1080p Full HD (credit-free; never defaults to billed 4K):
gflow video upscale <MEDIA_UUID> --scale 1080p --project "<PROJECT_ID>" --out ./upscaled --json
# Note: --scale 4k spends Ultra credits; --scale 270p exports an animated GIF; unlisted scales exit 22.

# Single-clip Omni video-to-video edit (0–5 local --ref images):
gflow video edit shot_01.mp4 "Add gentle autumn rain streaks while preserving subject motion" \
  --model omni-1.2-flash --max-credits 15 --out-file shot_01_rain.mp4 --json
```

### 6. Multi-Scene `gflow movie` (`movie.toml`) Batch Template
For large multi-scene projects managed natively through `gflow movie`, keep `movie.toml` in the local task folder (outside Git):
```toml
title = "Photosynthesis Lab Overview"
aspect = "16:9"
model = "veo-lite"
max_credits_per_clip = 10

[[scenes]]
id = "scene_01"
initial_frame = "storyboard/shot_01.jpg"
prompt = "Camera slowly pushes in on sunlit green leaf chloroplasts. Audio: soft rustling breeze; no dialogue, no background music."

[[scenes]]
id = "scene_02"
initial_frame = "storyboard/shot_02.jpg"
prompt = "Static locked-off macro shot as tiny oxygen bubbles rise from submerged elodea leaf in glass beaker. Audio: subtle water fizz; no dialogue, no background music."
```

## Fail-Loud Exit Code Reference

| Exit Code | Meaning | Required Agent Action |
| --- | --- | --- |
| `6` | `MediaDownloadError`: generation finished in Flow (`charged: yes`), only local transfer failed | **Never re-submit** (that double-bills). Recover for free via `gflow data download <completed_media_id> --out <dir> --json` |
| `11` | Invalid CLI option/model combination (e.g., `--resolution` passed on Veo, or image ID passed to `data download`) | Fix flags locally (`compile_flow_prompts.py` prevents this pre-submit); no credits spent |
| `15` | `BrowserSessionClosedError` (`retryable: true`): ephemeral Playwright page closed mid-call | Check `gflow data list videos` if billed; otherwise wait 2–3 s and retry once with a fresh client |
| `22` | Requested `--scale` in `gflow video upscale` is not listed by Flow for that clip | Fall back to `720p` download + local Lanczos 1080p normalization in `assemble_video.py` |
| `28` | Required Flow classic UI arm unreachable | Stop retries and fall back to Browser Mode ([browser-recovery.md](browser-recovery.md)) |
| `36` | Shape not yet driven on `flow.google.com` (e.g. `r2v` by media UUID instead of local `--ref` file, or mismatched extend aspect) | Pass local `--ref` files or execute that single operation in Browser Mode |
| `45` | Flow's live pre-submit credit quote is unreadable or exceeds `--max-credits` | Do NOT bypass with `--no-max-credits`; report live cost to the user and request budget confirmation |
| `46` | `UploadConsentRequiredError` (first upload on account, `charged: no`) | Pause and ask the account owner to run `gflow auth accept-upload-terms` themselves |

## Post-Run Verification

`gflow-cli` completion only proves a file landed on disk. Always run:
1. `python3 scripts/inspect_media.py <clip.mp4> --decode`
2. `uv run --with "google-genai>=2.33.0" python3 scripts/verify_video_clips.py --manifest clip_qa_manifest.json`
3. Record actual credits consumed, model, dimensions, duration, and SHA-256 hashes in the local task ledger.
