#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
if [ ! -f .venv/Scripts/python ] && [ ! -f .venv/bin/python ]; then
  echo "[setup] creating venv ..."
  python -m venv .venv
fi
# Windows(Git Bash) 用 Scripts/, *nix 用 bin/
if [ -f .venv/Scripts/activate ]; then source .venv/Scripts/activate
else source .venv/bin/activate; fi
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
