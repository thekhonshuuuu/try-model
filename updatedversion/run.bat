@echo off
REM Stock Price Predictor - Run Script for Windows
REM This script sets up and runs the Streamlit application

echo ================================================
echo   📈 Stock Price Predictor
echo   AI-Powered 30-Day Forecasting
echo ================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed. Please install Python 3.8 or higher.
    pause
    exit /b 1
)

echo ✅ Python found
python --version
echo.

REM Check if pip is installed
pip --version >nul 2>&1
if errorlevel 1 (
    echo ❌ pip is not installed. Please install pip.
    pause
    exit /b 1
)

echo ✅ pip found
echo.

REM Install dependencies if needed
echo 📦 Checking dependencies...
python -c "import streamlit" >nul 2>&1
if errorlevel 1 (
    echo ⚠️  Dependencies not found. Installing...
    pip install -r requirements.txt
    echo.
)

echo ✅ All dependencies installed
echo.

REM Run the Streamlit app
echo 🚀 Starting Stock Price Predictor...
echo 📍 The app will open in your browser at http://localhost:8501
echo.
echo 💡 Tip: Press Ctrl+C to stop the server
echo.
echo ================================================
echo.

streamlit run app.py
