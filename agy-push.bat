@echo off
setlocal EnableExtensions

title Agy Sync - PUSH (Send Updates to GitHub)

set "REPO_URL=https://github.com/thesainty/agy-setup-sync.git"
set "REPO_DIR=%USERPROFILE%\Documents\agy-setup-sync"

REM Auto-detect existing sync repo (same folder -> Home D:\ -> Office Documents)
if exist "%~dp0push-from-home.ps1" (
    set "REPO_DIR=%~dp0"
    if "%REPO_DIR:~-1%"=="\" set "REPO_DIR=%REPO_DIR:~0,-1%"
) else if exist "D:\Antigravity\agy-setup-sync\.git" (
    set "REPO_DIR=D:\Antigravity\agy-setup-sync"
)

echo ==================================================
echo   Agy Sync - PUSH this PC's updates to GitHub
echo   Repo: %REPO_DIR%
echo ==================================================
echo.

where git >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Git is not installed or not in PATH on this PC.
    echo Please install Git ^(user/portable install works without admin^) and re-run.
    echo.
    pause
    exit /b 1
)

if not exist "%REPO_DIR%\.git" (
    echo First-time setup: cloning your private sync repo...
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

powershell -NoProfile -ExecutionPolicy Bypass -File "%REPO_DIR%\push-from-home.ps1"
if errorlevel 1 (
    echo.
    echo [ERROR] Push failed. See the message above.
    echo If GitHub login expired, run "gh auth login" or sign in when prompted.
    echo.
    pause
    exit /b 1
)

echo.
echo ==================================================
echo   Push complete! Your other PC can now run agy-pull.bat
echo ==================================================
echo.
pause
endlocal
