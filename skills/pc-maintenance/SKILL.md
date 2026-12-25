---
name: pc-maintenance
description: >-
  Safety-first Windows PC maintenance, disk space audit, rebuildable cache cleanup,
  startup app check, and Microsoft Defender antivirus health/scan workflow.
  Use when Yeto asks for a PC checkup, disk cleanup, freeing C: drive space,
  checking what's eating storage, checking startup apps, or running a Defender scan.
---

# Safety-First Windows PC Maintenance

Keep Yeto's Windows PC fast, clean, and safe — without ever touching user data,
app settings, project files, drafts, or aggressive registry cleaners.

## Hard Safety Rules

1. **Read-only first:** Always show disk usage and what will be cleaned before deleting anything outside the verified safe cache list.
2. **Verified safe caches ONLY** (100% rebuildable, zero user data loss):
   - `$env:LOCALAPPDATA\Temp`
   - `C:\Windows\Temp`
   - `$env:LOCALAPPDATA\npm-cache`
   - `$env:USERPROFILE\.cache`
   - `$env:USERPROFILE\.gradle\caches`
3. **Never touch without explicit per-folder confirmation:** `Documents`, `Desktop`, `Downloads`, `Pictures`, `Videos`, browser profiles, CapCut `User Data` drafts, `.gemini\antigravity\conversations`, or the Windows Registry.
4. **Always skip NTFS junctions (`/XJ` in `robocopy`)** when measuring `C:` so Drive `D:` targets (like `D:\Antigravity\skills`) are never double-counted.

## Standard Checkup Workflow

### 1. Drive Free Space & Largest Folders
Check free space on `C:` and `D:` and list top folders using `robocopy <path> NULL /L /S /XJ /BYTES /NFL /NDL /NJH /NC /NS /R:0 /W:0`.

### 2. Safe Cache Cleanup
Record `C:` free GB before and after, clear only the verified safe cache folders above (using `-ErrorAction SilentlyContinue` to skip files locked by running apps), and report exact GB freed.

### 3. Microsoft Defender Health & Optional Scan
Check protection status:
```powershell
Get-MpComputerStatus | Select-Object AntivirusEnabled, RealTimeProtectionEnabled, AntivirusSignatureAge, QuickScanAge
```
If requested, trigger an on-demand scan:
- Quick scan: `Start-MpScan -ScanType QuickScan`
- Full scan: `Start-MpScan -ScanType FullScan`

### 4. Startup Apps Audit (Read-Only)
List startup items so Yeto can disable heavy ones in Task Manager → Startup apps:
```powershell
Get-CimInstance Win32_StartupCommand | Select-Object Name, Command, Location | Format-Table -AutoSize
```

## Installed Open-Source / Free Essentials
- **BleachBit** — Open-source system & browser cache cleaner.
- **WizTree** — Instant visual NTFS disk-space analyzer.
- **Chris Titus Tech WinUtil** (`ChrisTitusTech/winutil`) — Run interactively in an **Administrator** PowerShell window anytime for official Windows tweaks/fixes:
  ```powershell
  irm "https://christitus.com/win" | iex
  ```
