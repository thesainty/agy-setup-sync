# Run this on your OFFICE PC to pull the exact Home PC setup
$ErrorActionPreference = "Stop"
$RepoDir = $PSScriptRoot
$GeminiConfig = Join-Path $env:USERPROFILE ".gemini\config"
$SkillsDst = Join-Path $GeminiConfig "skills"

Set-Location $RepoDir
Write-Host "Pulling latest setup from GitHub..." -ForegroundColor Cyan
git pull --ff-only

New-Item -ItemType Directory -Force -Path $GeminiConfig | Out-Null
Copy-Item -Path (Join-Path $RepoDir "GEMINI.md") -Destination (Join-Path $GeminiConfig "GEMINI.md") -Force

$SkillsSrc = Join-Path $RepoDir "skills"
robocopy $SkillsSrc $SkillsDst /MIR /XD .git node_modules .venv __pycache__ /NFL /NDL /NJH /NJS /NC /NS | Out-Null
if ($LASTEXITCODE -gt 7) { throw "Robocopy failed with exit code $LASTEXITCODE" }

Write-Host "Done! Synced GEMINI.md and $((Get-ChildItem $SkillsDst -Directory).Count) skills into $GeminiConfig" -ForegroundColor Green
Write-Host "Restart Antigravity (or open a new chat) to pick up all skills and nicknames." -ForegroundColor Yellow
