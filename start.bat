@echo off
chcp 65001 >nul
title Agent Debate Arena Launcher
cd /d "%~dp0"

echo ============================================
echo   Agent Debate Arena - One-Click Start
echo ============================================
echo.

where python >nul 2>nul
if errorlevel 1 (
  echo [ERROR] python not found. Install Python 3.10+ and add to PATH.
  echo         https://www.python.org/downloads/
  pause
  exit /b 1
)

where npm >nul 2>nul
if errorlevel 1 (
  echo [ERROR] npm not found. Install Node.js 20+ and add to PATH.
  echo         https://nodejs.org/
  pause
  exit /b 1
)

if not exist "backend\.venv\Scripts\python.exe" (
  echo [Backend] First run: creating venv and installing deps ^(~1-2 min^)...
  python -m venv backend\.venv
  if errorlevel 1 ( echo [ERROR] venv creation failed. & pause & exit /b 1 )
  backend\.venv\Scripts\python -m pip install --upgrade pip
  backend\.venv\Scripts\python -m pip install -r backend\requirements.txt
  if errorlevel 1 ( echo [ERROR] backend deps install failed. & pause & exit /b 1 )
)

if not exist "frontend\node_modules" (
  echo [Frontend] First run: installing deps ^(~1-2 min^)...
  pushd frontend
  call npm install
  popd
  if errorlevel 1 ( echo [ERROR] frontend deps install failed. & pause & exit /b 1 )
)

echo.
echo [Start] Backend  http://127.0.0.1:8000
start "DebateArena-Backend" cmd /k "cd /d %~dp0backend && .venv\Scripts\python -m uvicorn app.main:app --host 127.0.0.1 --port 8000"

echo [Start] Frontend http://localhost:5173
start "DebateArena-Frontend" cmd /k "cd /d %~dp0frontend && npm run dev"

echo.
echo ============================================
echo   Started! Open in browser: http://localhost:5173
echo.
echo   Stop: close the Backend and Frontend windows.
echo   If page won't open, wait a few seconds and refresh.
echo ============================================
echo.
pause
