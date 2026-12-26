# Run this on EITHER PC (Home or Office) when you're done working to push skills, GEMINI.md, and recent chats
$ErrorActionPreference = "Stop"
$RepoDir = $PSScriptRoot
$GeminiConfig = Join-Path $env:USERPROFILE ".gemini\config"

Set-Location $RepoDir
Write-Host "Checking GitHub for updates first..." -ForegroundColor Cyan
git pull --ff-only
if ($LASTEXITCODE -ne 0) { throw "git pull failed. Run agy-pull.bat or resolve conflicts first." }

Write-Host "Syncing from $GeminiConfig into $RepoDir..." -ForegroundColor Cyan
Copy-Item -Path (Join-Path $GeminiConfig "GEMINI.md") -Destination (Join-Path $RepoDir "GEMINI.md") -Force

$SkillsSrc = Join-Path $GeminiConfig "skills"
$SkillsDst = Join-Path $RepoDir "skills"
robocopy $SkillsSrc $SkillsDst /MIR /XD .git node_modules .venv __pycache__ /NFL /NDL /NJH /NJS /NC /NS | Out-Null
if ($LASTEXITCODE -gt 7) { throw "Robocopy failed with exit code $LASTEXITCODE" }

# Export recent conversations as lightweight Markdown transcripts (merges with existing convos from other PCs)
& (Join-Path $RepoDir "export-convos.ps1")

Set-Location $RepoDir
git add -A
$status = git status --porcelain
if (-not $status) {
  Write-Host "Already up to date - nothing new to push!" -ForegroundColor Green
  exit 0
}

$pc = $env:COMPUTERNAME
$msg = "Sync Antigravity setup & convos from $pc ($(Get-Date -Format 'yyyy-MM-dd HH:mm'))"
git commit -m $msg
if ($LASTEXITCODE -ne 0) { throw "git commit failed with exit code $LASTEXITCODE" }
git push
if ($LASTEXITCODE -ne 0) { throw "git push failed with exit code $LASTEXITCODE" }
Write-Host "Pushed latest setup & conversations from $pc to GitHub!" -ForegroundColor Green
