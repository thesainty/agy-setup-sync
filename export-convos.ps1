# Exports Antigravity conversations as lightweight Markdown transcripts into .\convos\
param(
  [int]$MaxConvos = 50
)
$ErrorActionPreference = "Stop"
$RepoDir = $PSScriptRoot
$BrainDir = Join-Path $env:USERPROFILE ".gemini\antigravity\brain"
$OutDir = Join-Path $RepoDir "convos"
New-Item -ItemType Directory -Force -Path $OutDir | Out-Null

function Redact-Secrets([string]$text) {
  if (-not $text) { return "" }
  $t = $text
  $t = [regex]::Replace($t, '(?i)(gh[pousr]_[A-Za-z0-9_]{20,})', '[REDACTED_GH_TOKEN]')
  $t = [regex]::Replace($t, '(?i)(sk-[A-Za-z0-9_-]{20,})', '[REDACTED_API_KEY]')
  $t = [regex]::Replace($t, '(?i)(AIza[0-9A-Za-z_-]{30,})', '[REDACTED_GOOGLE_KEY]')
  $t = [regex]::Replace($t, '(AQ\.[0-9A-Za-z_-]{30,})', '[REDACTED_GCP_KEY]')
  $t = [regex]::Replace($t, '(?i)(Bearer\s+[A-Za-z0-9._-]{20,})', 'Bearer [REDACTED]')
  return $t
}

if (-not (Test-Path $BrainDir)) {
  Write-Host "No Antigravity brain directory found at $BrainDir" -ForegroundColor Yellow
  exit 0
}

$convDirs = Get-ChildItem -Path $BrainDir -Directory |
  Where-Object { Test-Path (Join-Path $_.FullName ".system_generated\logs\transcript.jsonl") } |
  Sort-Object LastWriteTime -Descending |
  Select-Object -First $MaxConvos

$indexRows = @()
$exportedCount = 0

foreach ($dir in $convDirs) {
  $convId = $dir.Name
  $transcriptPath = Join-Path $dir.FullName ".system_generated\logs\transcript.jsonl"
  $lines = Get-Content -Path $transcriptPath -Encoding UTF8 -ErrorAction SilentlyContinue
  if (-not $lines) { continue }

  $messages = New-Object System.Collections.Generic.List[string]
  $firstTitle = ""
  $firstDate = ""
  $lastDate = ""
  $turnCount = 0

  foreach ($line in $lines) {
    if (-not $line.Trim()) { continue }
    try {
      $obj = $line | ConvertFrom-Json
    } catch { continue }

    if ($obj.created_at) {
      if (-not $firstDate) { $firstDate = $obj.created_at }
      $lastDate = $obj.created_at
    }

    if ($obj.source -eq "USER_EXPLICIT" -and $obj.type -eq "USER_INPUT" -and $obj.content) {
      $raw = [string]$obj.content
      $m = [regex]::Match($raw, '(?s)<USER_REQUEST>\s*(.*?)\s*</USER_REQUEST>')
      $clean = if ($m.Success) { $m.Groups[1].Value.Trim() } else { $raw.Trim() }
      $clean = Redact-Secrets $clean
      if (-not $clean) { continue }
      if (-not $firstTitle) {
        $oneLine = ($clean -replace '[\r\n]+', ' ').Trim()
        $firstTitle = if ($oneLine.Length -gt 70) { $oneLine.Substring(0, 70) + "..." } else { $oneLine }
      }
      $turnCount++
      $ts = if ($obj.created_at) { $obj.created_at } else { "" }
      $messages.Add("### Yeto ($ts)`n`n$clean`n")
    }
    elseif ($obj.source -eq "MODEL" -and $obj.type -eq "PLANNER_RESPONSE" -and $obj.content) {
      $clean = Redact-Secrets ([string]$obj.content).Trim()
      if (-not $clean) { continue }
      $ts = if ($obj.created_at) { $obj.created_at } else { "" }
      $messages.Add("### Agy ($ts)`n`n$clean`n")
    }
  }

  if ($messages.Count -eq 0) { continue }

  $datePrefix = if ($lastDate -match '^(\d{4}-\d{2}-\d{2})') { $Matches[1] } else { $dir.LastWriteTime.ToString("yyyy-MM-dd") }
  $shortId = $convId.Substring(0, [Math]::Min(8, $convId.Length))
  $fileName = "$datePrefix-$shortId.md"
  $outPath = Join-Path $OutDir $fileName

  $titleDisplay = if ($firstTitle) { $firstTitle } else { "Conversation $shortId" }
  $mdHeader = @"
# $titleDisplay

- **Conversation ID:** ``$convId``
- **Started:** $firstDate
- **Last Updated:** $lastDate
- **User Turns:** $turnCount

---

"@
  $fullMd = $mdHeader + ($messages -join "`n---`n`n")
  [System.IO.File]::WriteAllText($outPath, $fullMd, [System.Text.UTF8Encoding]::new($false))
  $exportedCount++
}

# Build INDEX.md from ALL conversation files in .\convos\ (merges Home + Office chats)
$allConvoFiles = Get-ChildItem -Path $OutDir -Filter "*.md" |
  Where-Object { $_.Name -ne "INDEX.md" } |
  Sort-Object Name -Descending

$indexRows = @()
foreach ($f in $allConvoFiles) {
  $head = Get-Content -Path $f.FullName -TotalCount 10 -Encoding UTF8 -ErrorAction SilentlyContinue
  $title = ($head | Where-Object { $_ -match '^#\s+' } | Select-Object -First 1) -replace '^#\s+', ''
  if (-not $title) { $title = $f.BaseName }
  $turns = (($head | Where-Object { $_ -match '^\-\s+\*\*User Turns:\*\*' } | Select-Object -First 1) -replace '.*\*\*User Turns:\*\*\s*', '').Trim()
  if (-not $turns) { $turns = "?" }
  $datePrefix = if ($f.BaseName -match '^(\d{4}-\d{2}-\d{2})') { $Matches[1] } else { "" }
  $shortId = if ($f.BaseName -match '-([^-]+)$') { $Matches[1] } else { $f.BaseName }
  $safeTitle = $title -replace '\|', '\/'
  $indexRows += "| $datePrefix | [$safeTitle](./$($f.Name)) | $turns | ``$shortId`` |"
}

$totalCount = $allConvoFiles.Count
$indexMd = @"
# Synced Conversations Index

Updated: $(Get-Date -Format 'yyyy-MM-dd HH:mm') ($totalCount conversations across PCs)

| Last Updated | Topic | Turns | ID |
| :--- | :--- | :---: | :--- |
$($indexRows -join "`n")
"@
[System.IO.File]::WriteAllText((Join-Path $OutDir "INDEX.md"), $indexMd, [System.Text.UTF8Encoding]::new($false))
Write-Host "Exported $exportedCount local conversations ($totalCount total in $OutDir)" -ForegroundColor Green
