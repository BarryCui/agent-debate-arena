@echo off
cd /d %~dp0
if not exist .venv\Scripts\python.exe (
  echo [setup] creating venv ...
  python -m venv .venv
)
call .venv\Scripts\activate
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
