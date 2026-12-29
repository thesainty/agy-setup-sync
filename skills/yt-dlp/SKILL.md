---
name: yt-dlp
description: Download videos, shorts, reels, playlists, audio tracks, thumbnails, subtitles, or metadata from YouTube, Instagram, TikTok, X/Twitter, and 1,000+ sites using yt-dlp and FFmpeg. Use when the user shares a media URL or asks to download, clip, extract audio, or grab captions/transcripts from online video.
---

# yt-dlp Media Download & Extraction

Use `yt-dlp` (installed with `ffmpeg` and `deno`) to download and extract online video, audio, clips, subtitles, and metadata cleanly on Windows PowerShell.

## PowerShell Quoting Rule

Always wrap URLs and format selectors in **single quotes** (`'...'`) in PowerShell so `&`, `?`, `;`, and `%` are not interpreted by the shell:

```powershell
yt-dlp 'https://www.youtube.com/watch?v=VIDEO_ID&list=PLAYLIST_ID'
```

## Common Recipes

### 1. Best MP4 (Editing / Reels / NLE Compatible — H.264 + AAC)
Use this by default for `C:\Reels Studio`, FFmpeg, Remotion, or Premiere/DaVinci workflows so you avoid AV1/VP9/Opus compatibility issues:

```powershell
yt-dlp -f 'bv*[vcodec^=avc1]+ba[acodec^=mp4a]/b[ext=mp4]/bv*+ba/b' --merge-output-format mp4 -o '%(title)s.%(ext)s' '<URL>'
```

### 2. Best Quality (Any Codec, Auto-Merged)
```powershell
yt-dlp -f 'bv*+ba/b' --merge-output-format mp4 -o '%(title)s.%(ext)s' '<URL>'
```

### 3. Extract Audio Only (MP3 or WAV)
```powershell
# MP3 (best VBR quality)
yt-dlp -x --audio-format mp3 --audio-quality 0 -o '%(title)s.%(ext)s' '<URL>'

# WAV (uncompressed for editing / Whisper / TTS reference)
yt-dlp -x --audio-format wav -o '%(title)s.%(ext)s' '<URL>'
```

### 4. Download a Specific Time Range (Clip)
Avoid downloading an entire long video when only a segment is needed:

```powershell
yt-dlp --download-sections '*00:01:15-00:02:00' --force-keyframes-at-cuts -f 'bv*[vcodec^=avc1]+ba[acodec^=mp4a]/b[ext=mp4]/b' --merge-output-format mp4 -o '%(title)s_clip.%(ext)s' '<URL>'
```

### 5. Subtitles / Auto-Captions Only (No Video)
```powershell
yt-dlp --skip-download --write-subs --write-auto-subs --sub-langs 'en.*' --sub-format srt --convert-subs srt -o '%(title)s.%(ext)s' '<URL>'
```

### 6. Inspect Available Formats or Metadata
```powershell
# List all video/audio streams
yt-dlp -F '<URL>'

# Dump metadata JSON without downloading
yt-dlp --dump-json --no-warnings '<URL>'
```

### 7. Playlists & Batch Downloads
```powershell
# Save into a numbered playlist folder
yt-dlp -f 'bv*[vcodec^=avc1]+ba[acodec^=mp4a]/b[ext=mp4]/b' --merge-output-format mp4 -o '%(playlist_title)s/%(playlist_index)02d - %(title)s.%(ext)s' '<PLAYLIST_URL>'

# Single video only even if URL has &list=...
yt-dlp --no-playlist '<URL>'
```

### 8. Thumbnail Download
```powershell
yt-dlp --skip-download --write-thumbnail --convert-thumbnails png -o '%(title)s.%(ext)s' '<URL>'
```

## Troubleshooting

- **Login / Age-gated / Instagram / X videos:** Pass `--cookies-from-browser chrome` (or `edge` / `firefox`). On Windows, Chromium-based browsers lock their cookie DB while open — if cookie extraction fails, close the browser or export a `cookies.txt` file and pass `--cookies cookies.txt`.
- **Rate limits or 403 errors:** Update `yt-dlp` first (`winget upgrade yt-dlp.yt-dlp`).
- **Clean filenames for scripts:** Add `--restrict-filenames` to replace spaces and special characters with ASCII underscores.
- **Output directory:** Use `-P 'C:\path\to\folder'` instead of changing working directories.
