@echo off
cd /d "%~dp0"
where py >nul 2>nul
if not errorlevel 1 (
    start "BABYMETALCLUB Demo Server" cmd /k "py -3 -m http.server 8000 --bind 127.0.0.1"
    goto open
)
where python >nul 2>nul
if not errorlevel 1 (
    start "BABYMETALCLUB Demo Server" cmd /k "python -m http.server 8000 --bind 127.0.0.1"
    goto open
)
where node >nul 2>nul
if not errorlevel 1 (
    start "BABYMETALCLUB Demo Server" cmd /k "node scripts/serve.mjs"
    goto open
)
echo Python 3 or Node.js is required for the local server.
echo You can open index.html directly, but local storage sharing depends on the browser.
pause
exit /b 1
:open
timeout /t 2 /nobreak >nul
start "" "http://127.0.0.1:8000/"
