# 🚀 NEPSE Intelligence Platform - Deployment Guide

## 📋 Pre-Deployment Checklist

- [ ] Python 3.8+ installed
- [ ] pip package manager available
- [ ] 2GB RAM minimum
- [ ] 500MB disk space

---

## 🔧 Installation Steps

### Step 1: Clone/Extract Files

```bash
cd nepse-intelligence
```

### Step 2: Create Virtual Environment (Recommended)

```bash
# Create virtual environment
python -m venv venv

# Activate on Windows
venv\Scripts\activate

# Activate on Mac/Linux
source venv/bin/activate
```

### Step 3: Install Core Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Install Optional Features

**For LSTM Models:**
```bash
pip install tensorflow
```

**For Sentiment Analysis:**
```bash
pip install transformers torch
```

### Step 5: Prepare Data

```bash
# Create data folder
mkdir clean_ohlc

# Add CSV files (SYMBOL.csv format)
```

### Step 6: Run Application

```bash
streamlit run app.py
```

**Access at**: `http://localhost:8501`

---

## 📁 CSV Data Format

```csv
Date,Open,High,Low,Close,Volume
2024-01-01,1850,1875,1840,1865,125000
```

**Requirements:**
- Date in YYYY-MM-DD format
- OHLCV columns
- Trading days only
- Sorted by date

---

## 🔍 Troubleshooting

### Module not found
```bash
pip install -r requirements.txt --force-reinstall
```

### Port already in use
```bash
streamlit run app.py --server.port=8502
```

### TensorFlow issues
```bash
# Disable in Settings page
# Or reinstall:
pip uninstall tensorflow
pip install tensorflow
```

---

**Happy Deploying! 🚀**
