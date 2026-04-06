@echo off
REM Myntra Sales Agent - Streamlit Launcher

echo.
echo ============================================
echo  MYNTRA SALES AGENT - Starting...
echo ============================================
echo.

cd /d "%~dp0"

REM Check if streamlit is installed
python -c "import streamlit" >nul 2>&1
if %errorlevel% neq 0 (
    echo Error: Streamlit not found. Installing dependencies...
    pip install -r requirements.txt
)

REM Start the Streamlit app
echo Starting Streamlit application...
echo Open your browser to http://localhost:8501
echo.

streamlit run app.py

pause
