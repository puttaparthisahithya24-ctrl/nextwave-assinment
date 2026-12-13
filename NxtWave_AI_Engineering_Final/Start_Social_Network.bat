@echo off
cd /d "%~dp0"
set "OLLAMA_MODEL=qwen3:4b"
echo Opening the social network. Go to http://127.0.0.1:8000
python social.py
pause
