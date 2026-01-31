# 📊 NEPSE Stock Intelligence Platform

**Complete Stock Analysis, Prediction & Sentiment System for Nepal Stock Exchange**

---

## 🎯 Features

### ✅ What's Working (No Optional Dependencies Needed)
- ✅ **Stock Data Loading** from `clean_OHLC/` folder
- ✅ **Technical Analysis**: RSI, MACD, Bollinger Bands, Moving Averages
- ✅ **Random Forest Prediction**: 7-60 day forecasting
- ✅ **Gradient Boosting**: Alternative prediction model
- ✅ **Interactive Charts**: Candlestick, indicators, predictions
- ✅ **Rule-based Sentiment**: Keyword analysis (no BERT needed)

### 🔧 Enhanced Features (With Optional Dependencies)
- 🤖 **LSTM Prediction** (requires TensorFlow)
- 🧠 **BERT Sentiment** (requires transformers + torch)
- ⚡ **XGBoost** (requires xgboost)

---

## 🚀 Quick Start

### Step 1: Install Core Dependencies

```bash
pip install streamlit pandas numpy plotly scikit-learn requests
```

### Step 2: Prepare Data

```bash
# Create data folder
mkdir clean_OHLC

# Add your CSV files
# Format: clean_OHLC/NABIL.csv
# Columns: Date, Open, High, Low, Close, Volume, Turnover
```

### Step 3: Run Application

```bash
streamlit run app.py
```

**Access at**: `http://localhost:8501`

---

## 📁 CSV Data Format

Your CSV files must follow this structure:

```csv
Date,Open,High,Low,Close,Volume,Turnover
2024-01-01,1850,1875,1840,1865,125000,230000000
2024-01-02,1865,1890,1860,1880,142000,265000000
```

**Requirements:**
- ✅ `Date` column in YYYY-MM-DD format
- ✅ OHLC columns (Open, High, Low, Close)
- ✅ `Volume` column (required)
- ✅ `Turnover` column (optional)
- ✅ Trading days only (no weekends)
- ✅ Sorted by date (oldest to newest)

**File Naming**: `{SYMBOL}.csv` (e.g., `NABIL.csv`, `NICA.csv`)

---

## 🔧 Optional Features Setup

### 🤖 Enable LSTM Prediction

```bash
# For regular systems
pip install tensorflow

# For CPU-only systems (lighter)
pip install tensorflow-cpu
```

### 🧠 Enable BERT Sentiment Analysis

```bash
# Install transformers
pip install transformers torch

# For CPU-only PyTorch (smaller download)
pip install torch --index-url https://download.pytorch.org/whl/cpu
```

### ⚡ Enable XGBoost

```bash
pip install xgboost
```

### 📦 Install Everything

```bash
pip install -r requirements.txt
pip install tensorflow transformers torch xgboost
```

---

## 📊 Project Structure

```
nepse_stock_platform/
│
├── app.py                      # Main Streamlit application
├── data_loader.py              # CSV data loading
├── technical_analysis.py       # Indicators (RSI, MACD, etc.)
├── prediction_engine.py        # LSTM, XGBoost, Random Forest
├── sentiment_analysis.py       # BERT + Reddit analysis
│
├── clean_OHLC/                 # Stock data folder
│   ├── NABIL.csv
│   ├── NICA.csv
│   └── ...
│
├── requirements.txt            # Dependencies
└── README.md                   # This file
```

---

## 🎯 Usage Guide

### 1️⃣ Technical Analysis Tab

**Features:**
- 📈 Candlestick chart with volume
- 📊 Moving averages (SMA 20, 50)
- 🎯 RSI indicator with overbought/oversold zones
- 📉 Recent data table

**Usage:**
1. Select stock from sidebar
2. Choose time period
3. View charts and indicators

### 2️⃣ Price Prediction Tab

**Features:**
- 🤖 Multiple ML models (LSTM, XGBoost, Random Forest)
- 📅 Predict 7-60 days ahead
- 📊 Prediction visualization
- 📈 Model performance metrics (RMSE, MAE, R²)

**Usage:**
1. Select prediction model
2. Set prediction horizon
3. Click "Generate Prediction"
4. View predicted price and chart

**Models:**
- **LSTM**: Best for long-term trends (requires TensorFlow)
- **XGBoost**: Fast and accurate (requires xgboost)
- **Random Forest**: Always available, balanced performance

### 3️⃣ Sentiment Analysis Tab

**Features:**
- 📥 Fetch live data from r/NepalStock
- 📊 Overall sentiment distribution
- 📈 Stock-specific sentiment ratings
- 🚀 Buy/Sell/Hold recommendations

**Sentiment Ratings:**
| Score | Rating | Signal |
|-------|--------|--------|
| > 0.7 | 🚀 Strong Buy | Very Positive |
| 0.55-0.7 | ✅ Buy | Positive |
| 0.45-0.55 | ⚖️ Hold | Neutral |
| 0.3-0.45 | ❌ Sell | Negative |
| < 0.3 | 🔻 Strong Sell | Very Negative |

**Usage:**
1. Click "Fetch Fresh Data" or upload JSON/CSV
2. View overall sentiment
3. Check stock-specific ratings
4. Make informed decisions

---

## 🐛 Debugging Guide

### ❌ PROBLEM: Import Errors

**Error:**
```
ModuleNotFoundError: No module named 'sentiment'
```

**Solution:**
```bash
# The new structure doesn't use 'sentiment' package
# All files are in root directory
# Make sure you're running from the nepse_stock_platform folder
```

### ❌ PROBLEM: No Data Found

**Error:**
```
No stock data found in clean_OHLC/ folder
```

**Solution:**
```bash
# Create folder and add CSV files
mkdir clean_OHLC
# Add files: clean_OHLC/NABIL.csv, etc.
```

### ❌ PROBLEM: TensorFlow Not Available

**Error:**
```
TensorFlow not available. Using Random Forest instead.
```

**Solution:**
```bash
# This is not an error! System automatically falls back
# To enable LSTM:
pip install tensorflow
```

### ❌ PROBLEM: BERT Not Working

**Error:**
```
Using fallback sentiment analysis (BERT not available)
```

**Solution:**
```bash
# Install transformers
pip install transformers torch

# For CPU-only:
pip install torch --index-url https://download.pytorch.org/whl/cpu
```

### ❌ PROBLEM: CSV Loading Failed

**Solution:**
1. Check CSV has `Date` column
2. Verify date format: YYYY-MM-DD
3. Ensure OHLCV columns exist
4. Check file encoding (should be UTF-8)

---

## 💡 Architecture Decisions

### ✅ Why This Architecture?

**1. No Circular Dependencies**
- Each module is self-contained
- No cross-imports between modules
- `app.py` only imports from modules

**2. Graceful Degradation**
- Works without optional dependencies
- Automatic fallbacks (LSTM → Random Forest)
- No crashes on missing packages

**3. Clean Folder Structure**
- All stock data in one folder: `clean_OHLC/`
- No nested `sentiment/` package
- Simple file naming

**4. CPU-Safe by Default**
- BERT uses `device=-1` (CPU only)
- No CUDA requirements
- Works on any machine

**5. Production-Ready**
- Comprehensive error handling
- Progress bars for long operations
- Clear user feedback
- No placeholders

---

## 📈 Performance Tips

### For Faster Predictions
- Use Random Forest (fastest)
- Reduce prediction horizon (7 days instead of 60)
- Limit historical data period

### For Better Accuracy
- Use LSTM for trending stocks
- Use XGBoost for volatile stocks
- Include more historical data (2 years)

### For Memory Efficiency
- Don't load all stocks at once
- Clear cache periodically
- Use CPU-only versions of packages

---

## 🔒 Disclaimer

⚠️ **IMPORTANT**: This system is for **educational purposes only**.

- ❌ NOT financial advice
- ❌ NOT guaranteed accuracy
- ❌ NOT for production trading
- ✅ FOR learning and analysis

**Always:**
- Do your own research
- Consult financial advisors
- Understand risks before trading
- Never invest more than you can afford to lose

---

## 🎓 What You Learned

### Technical Skills
✅ Stock data processing  
✅ Technical indicator calculation  
✅ LSTM time-series prediction  
✅ XGBoost regression  
✅ BERT sentiment analysis  
✅ Streamlit application development  
✅ Data visualization with Plotly  

### System Design
✅ Modular architecture  
✅ Error handling  
✅ Graceful degradation  
✅ CPU-safe ML models  
✅ Production best practices  

---

## 🆘 Support

### Common Issues

**Issue**: Slow predictions  
**Fix**: Use Random Forest or reduce data

**Issue**: Out of memory  
**Fix**: Install CPU-only versions

**Issue**: BERT not loading  
**Fix**: System falls back to rule-based (still works!)

**Issue**: Reddit fetch fails  
**Fix**: Use sample data or upload file

---

## 📞 Getting Help

1. ✅ Check this README
2. ✅ Review code comments
3. ✅ Test with sample data
4. ✅ Verify CSV format
5. ✅ Check dependencies installed

---

**Built for NEPSE traders and learners 🚀**

*Transform data into insights. Make informed decisions.*

---

## 🎉 Ready to Start!

```bash
# Install
pip install streamlit pandas numpy plotly scikit-learn requests

# Run
streamlit run app.py

# Enjoy! 📊
```
