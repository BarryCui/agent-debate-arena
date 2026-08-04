#!/usr/bin/env bash
# Agent Debate Arena - One-Click Start (Mac / Linux / Git Bash)
set -e
cd "$(dirname "$0")"

echo "============================================"
echo "  Agent Debate Arena - One-Click Start"
echo "============================================"
echo

command -v python >/dev/null 2>&1 || { echo "[ERROR] python not found. Install Python 3.10+"; exit 1; }
command -v npm >/dev/null 2>&1 || { echo "[ERROR] npm not found. Install Node.js 20+"; exit 1; }

# Backend venv
if [ ! -f backend/.venv/Scripts/python.exe ] && [ ! -f backend/.venv/bin/python ]; then
  echo "[Backend] First run: creating venv and installing deps (~1-2 min)..."
  python -m venv backend/.venv
  backend/.venv/Scripts/python -m pip install -r backend/requirements.txt 2>/dev/null \
    || backend/.venv/bin/python -m pip install -r backend/requirements.txt
fi
PY="$PWD/backend/.venv/Scripts/python"
[ -f "$PY" ] || PY="$PWD/backend/.venv/bin/python"

# Frontend deps
if [ ! -d frontend/node_modules ]; then
  echo "[Frontend] First run: installing deps (~1-2 min)..."
  ( cd frontend && npm install )
fi

echo
echo "[Start] Backend  http://127.0.0.1:8000"
( cd backend && PYTHONIOENCODING=utf-8 "$PY" -m uvicorn app.main:app --host 127.0.0.1 --port 8000 ) &
BACK=$!

echo "[Start] Frontend http://localhost:5173"
( cd frontend && npm run dev ) &
FRONT=$!

echo
echo "============================================"
echo "  Started! Open in browser: http://localhost:5173"
echo "  Stop: press Ctrl+C"
echo "============================================"

trap 'kill $BACK $FRONT 2>/dev/null' INT TERM
wait
