# Run this on your OFFICE PC to pull the exact Home PC setup & conversation transcripts
$ErrorActionPreference = "Stop"
$RepoDir = $PSScriptRoot
$GeminiConfig = Join-Path $env:USERPROFILE ".gemini\config"
$SkillsDst = Join-Path $GeminiConfig "skills"
$ConvosDst = Join-Path $GeminiConfig "convos"

Set-Location $RepoDir
Write-Host "Pulling latest setup & conversations from GitHub..." -ForegroundColor Cyan
git pull --ff-only
if ($LASTEXITCODE -ne 0) { throw "git pull failed with exit code $LASTEXITCODE" }

New-Item -ItemType Directory -Force -Path $GeminiConfig | Out-Null
Copy-Item -Path (Join-Path $RepoDir "GEMINI.md") -Destination (Join-Path $GeminiConfig "GEMINI.md") -Force

$SkillsSrc = Join-Path $RepoDir "skills"
robocopy $SkillsSrc $SkillsDst /MIR /XD .git node_modules .venv __pycache__ /NFL /NDL /NJH /NJS /NC /NS | Out-Null
if ($LASTEXITCODE -gt 7) { throw "Robocopy skills failed with exit code $LASTEXITCODE" }

$ConvosSrc = Join-Path $RepoDir "convos"
if (Test-Path $ConvosSrc) {
  robocopy $ConvosSrc $ConvosDst /E /NFL /NDL /NJH /NJS /NC /NS | Out-Null
  if ($LASTEXITCODE -gt 7) { throw "Robocopy convos failed with exit code $LASTEXITCODE" }
}

$skillCount = (Get-ChildItem $SkillsDst -Directory).Count
$convoCount = if (Test-Path $ConvosDst) { (Get-ChildItem $ConvosDst -Filter "*.md" | Where-Object { $_.Name -ne "INDEX.md" }).Count } else { 0 }
Write-Host "Done! Synced GEMINI.md, $skillCount skills, and $convoCount conversation transcripts into $GeminiConfig" -ForegroundColor Green
Write-Host "Open a new Antigravity chat (or restart) to pick up updates." -ForegroundColor Yellow
