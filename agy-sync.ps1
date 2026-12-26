# One-click SAFE two-way sync for Antigravity (Home PC <-> GitHub <-> Office PC)
# Merges GEMINI.md (newest wins), skills (additive + newest wins, no deletions), and convos (merged, no deletions).
$ErrorActionPreference = "Stop"
$RepoDir = $PSScriptRoot
$GeminiConfig = Join-Path $env:USERPROFILE ".gemini\config"
$LocalSkills = Join-Path $GeminiConfig "skills"
$LocalConvos = Join-Path $GeminiConfig "convos"
$LocalGemini = Join-Path $GeminiConfig "GEMINI.md"

$RepoSkills = Join-Path $RepoDir "skills"
$RepoConvos = Join-Path $RepoDir "convos"
$RepoGemini = Join-Path $RepoDir "GEMINI.md"

New-Item -ItemType Directory -Force -Path $GeminiConfig, $LocalSkills, $LocalConvos | Out-Null

# 1. Pull latest from GitHub
Set-Location $RepoDir
Write-Host "[1/4] Pulling latest updates from GitHub..." -ForegroundColor Cyan
git pull --ff-only
if ($LASTEXITCODE -ne 0) { throw "git pull failed with exit code $LASTEXITCODE" }

# 2. Sync GEMINI.md (newest file wins)
Write-Host "[2/4] Syncing GEMINI.md and merging skills (no deletions)..." -ForegroundColor Cyan
if (-not (Test-Path $LocalGemini) -and (Test-Path $RepoGemini)) {
  Copy-Item -Path $RepoGemini -Destination $LocalGemini -Force
} elseif ((Test-Path $LocalGemini) -and -not (Test-Path $RepoGemini)) {
  Copy-Item -Path $LocalGemini -Destination $RepoGemini -Force
} elseif ((Test-Path $LocalGemini) -and (Test-Path $RepoGemini)) {
  $localTime = (Get-Item $LocalGemini).LastWriteTimeUtc
  $repoTime  = (Get-Item $RepoGemini).LastWriteTimeUtc
  if ($repoTime -gt $localTime) {
    Copy-Item -Path $RepoGemini -Destination $LocalGemini -Force
  } elseif ($localTime -gt $repoTime) {
    Copy-Item -Path $LocalGemini -Destination $RepoGemini -Force
  }
}

# Merge skills both ways (/E /XO = copy new + newer files only, NEVER delete)
if (Test-Path $RepoSkills) {
  robocopy $RepoSkills $LocalSkills /E /XO /XD .git node_modules .venv __pycache__ /NFL /NDL /NJH /NJS /NC /NS | Out-Null
  if ($LASTEXITCODE -gt 7) { throw "Robocopy (repo -> local skills) failed with exit code $LASTEXITCODE" }
}
robocopy $LocalSkills $RepoSkills /E /XO /XD .git node_modules .venv __pycache__ /NFL /NDL /NJH /NJS /NC /NS | Out-Null
if ($LASTEXITCODE -gt 7) { throw "Robocopy (local -> repo skills) failed with exit code $LASTEXITCODE" }

# 3. Export local chats (read-only on real Antigravity history) and merge convos back to local
Write-Host "[3/4] Exporting & merging conversation transcripts..." -ForegroundColor Cyan
& (Join-Path $RepoDir "export-convos.ps1")
if (Test-Path $RepoConvos) {
  robocopy $RepoConvos $LocalConvos /E /NFL /NDL /NJH /NJS /NC /NS | Out-Null
  if ($LASTEXITCODE -gt 7) { throw "Robocopy (repo -> local convos) failed with exit code $LASTEXITCODE" }
}

# 4. Push any new updates from this PC to GitHub
Write-Host "[4/4] Checking if anything new needs to be pushed to GitHub..." -ForegroundColor Cyan
Set-Location $RepoDir
git add -A
$status = git status --porcelain
$skillCount = (Get-ChildItem $LocalSkills -Directory -ErrorAction SilentlyContinue).Count
$convoCount = (Get-ChildItem $LocalConvos -Filter "*.md" -ErrorAction SilentlyContinue | Where-Object { $_.Name -ne "INDEX.md" }).Count

if (-not $status) {
  Write-Host "Already in sync! ($skillCount skills, $convoCount merged conversations)" -ForegroundColor Green
  exit 0
}

$pc = $env:COMPUTERNAME
$msg = "Two-way sync from $pc ($(Get-Date -Format 'yyyy-MM-dd HH:mm'))"
git commit -m $msg
if ($LASTEXITCODE -ne 0) { throw "git commit failed with exit code $LASTEXITCODE" }
git push
if ($LASTEXITCODE -ne 0) { throw "git push failed with exit code $LASTEXITCODE" }

Write-Host "Done! Synced & pushed from $pc ($skillCount skills, $convoCount merged conversations)." -ForegroundColor Green
Write-Host "Open a new Antigravity chat (or restart) to pick up any new skills." -ForegroundColor Yellow
