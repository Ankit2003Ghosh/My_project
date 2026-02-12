@echo off
echo ==========================================
echo       Starting AI Summarizer
echo ==========================================

cd /d "%~dp0"

if not exist venv (
    echo Virtual environment not found!
    echo Please run the setup first or ensure 'venv' exists.
    pause
    exit /b
)

echo Activating virtual environment...
call venv\Scripts\activate.bat

echo Launching Gradio App...
python gradio_app.py

echo.
echo Application stopped.
pause
