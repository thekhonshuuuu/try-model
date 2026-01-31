#!/bin/bash

# Stock Price Predictor - Run Script
# This script sets up and runs the Streamlit application

echo "================================================"
echo "  📈 Stock Price Predictor"
echo "  AI-Powered 30-Day Forecasting"
echo "================================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✅ Python found: $(python3 --version)"
echo ""

# Check if pip is installed
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3 is not installed. Please install pip."
    exit 1
fi

echo "✅ pip found"
echo ""

# Check if requirements are installed
echo "📦 Checking dependencies..."
if ! python3 -c "import streamlit" &> /dev/null; then
    echo "⚠️  Dependencies not found. Installing..."
    pip3 install -r requirements.txt
    echo ""
fi

echo "✅ All dependencies installed"
echo ""

# Run the Streamlit app
echo "🚀 Starting Stock Price Predictor..."
echo "📍 The app will open in your browser at http://localhost:8501"
echo ""
echo "💡 Tip: Press Ctrl+C to stop the server"
echo ""
echo "================================================"
echo ""

streamlit run app.py
