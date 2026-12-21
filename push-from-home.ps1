# Run this on your HOME PC whenever you add/update skills or GEMINI.md
$ErrorActionPreference = "Stop"
$RepoDir = $PSScriptRoot
$GeminiConfig = Join-Path $env:USERPROFILE ".gemini\config"

Write-Host "Syncing from $GeminiConfig into $RepoDir..." -ForegroundColor Cyan
Copy-Item -Path (Join-Path $GeminiConfig "GEMINI.md") -Destination (Join-Path $RepoDir "GEMINI.md") -Force

$SkillsSrc = Join-Path $GeminiConfig "skills"
$SkillsDst = Join-Path $RepoDir "skills"
robocopy $SkillsSrc $SkillsDst /MIR /XD .git node_modules .venv __pycache__ /NFL /NDL /NJH /NJS /NC /NS | Out-Null
if ($LASTEXITCODE -gt 7) { throw "Robocopy failed with exit code $LASTEXITCODE" }

Set-Location $RepoDir
git add -A
$status = git status --porcelain
if (-not $status) {
  Write-Host "Already up to date — nothing new to push!" -ForegroundColor Green
  exit 0
}

$msg = "Sync Antigravity setup ($(Get-Date -Format 'yyyy-MM-dd HH:mm'))"
git commit -m $msg
git push
Write-Host "Pushed latest Home PC setup to GitHub!" -ForegroundColor Green
