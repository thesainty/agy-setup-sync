@echo off
setlocal EnableExtensions

title Sync Agy Setup (Office PC)

set "REPO_URL=https://github.com/thesainty/agy-setup-sync.git"
set "REPO_DIR=%USERPROFILE%\Documents\agy-setup-sync"

REM If this .bat is sitting inside an already-cloned repo, use that folder
if exist "%~dp0pull-to-office.ps1" (
    set "REPO_DIR=%~dp0"
    if "%REPO_DIR:~-1%"=="\" set "REPO_DIR=%REPO_DIR:~0,-1%"
)

echo ==================================================
echo   Agy Setup Sync - Office PC (No Admin Required)
echo ==================================================
echo.

REM 1. Check that Git is available
where git >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Git is not installed or not in PATH on this PC.
    echo Please install Git ^(user/portable install works without admin^) and re-run.
    echo.
    pause
    exit /b 1
)

REM 2. First-time clone if repo folder does not exist yet
if not exist "%REPO_DIR%\.git" (
    echo First-time setup: cloning your private sync repo...
    echo Target: "%REPO_DIR%"
    echo ^(If a browser window pops up, sign in to GitHub as thesainty.^)
    echo.
    git clone "%REPO_URL%" "%REPO_DIR%"
    if errorlevel 1 (
        echo.
        echo [ERROR] Could not clone the repository.
        echo Check your internet connection or GitHub sign-in, then try again.
        echo.
        pause
        exit /b 1
    )
    echo.
)

REM 3. Pull latest GEMINI.md, skills, and conversation transcripts
echo Running pull-to-office.ps1...
echo.
powershell -NoProfile -ExecutionPolicy Bypass -File "%REPO_DIR%\pull-to-office.ps1"
if errorlevel 1 (
    echo.
    echo [ERROR] Sync failed. See the message above.
    echo If GitHub login expired, run "gh auth login" or sign in when prompted.
    echo.
    pause
    exit /b 1
)

echo.
echo ==================================================
echo   All synced! Open a new Agy chat on this PC.
echo ==================================================
echo.
pause
endlocal
