# 🔧 Troubleshooting Guide

## 📋 Debug Checklist

Before reporting issues, verify:

- [ ] Python 3.8+ installed
- [ ] All core dependencies installed
- [ ] `clean_OHLC/` folder exists
- [ ] At least one CSV file in folder
- [ ] CSV has correct format
- [ ] Running from correct directory

---

## 🐛 Common Errors & Solutions

### 1️⃣ Import Errors

#### Error:
```python
ModuleNotFoundError: No module named 'sentiment'
```

#### Root Cause:
Old code structure used `sentiment/` package folder. New structure doesn't.

#### Solution:
```bash
# Make sure you're using the NEW files from nepse_stock_platform/
# NOT the old uploaded files

# Check file structure:
ls -la
# Should see: app.py, data_loader.py, technical_analysis.py, etc.
# Should NOT see: sentiment/ folder
```

---

### 2️⃣ Data Loading Errors

#### Error:
```
No stock data found in clean_OHLC/ folder
```

#### Root Cause:
- Folder doesn't exist
- Folder is empty
- Wrong folder name (case-sensitive!)

#### Solution:
```bash
# Create folder (exact name!)
mkdir clean_OHLC

# NOT: clean_ohlc, Clean_OHLC, or cleanOHLC

# Add CSV files
cp NABIL.csv clean_OHLC/
```

---

### 3️⃣ CSV Format Errors

#### Error:
```
CSV must have 'Date' column
```

#### Root Cause:
CSV missing required columns or wrong format.

#### Solution:
Check your CSV has:
```csv
Date,Open,High,Low,Close,Volume,Turnover
2024-01-01,1850,1875,1840,1865,125000,230000000
```

**Fix:**
1. First column must be named `Date` (capital D)
2. Date format: YYYY-MM-DD
3. OHLCV columns required
4. No missing values

---

### 4️⃣ TensorFlow Import Errors

#### Error:
```python
ImportError: cannot import name 'tf' from 'tensorflow'
```

#### Root Cause:
TensorFlow not installed or version mismatch.

#### Solution:
```bash
# Uninstall old version
pip uninstall tensorflow

# Install fresh
pip install tensorflow

# Or CPU-only version:
pip install tensorflow-cpu

# Verify:
python -c "import tensorflow as tf; print(tf.__version__)"
```

**Alternative**: Just use Random Forest (no TensorFlow needed!)

---

### 5️⃣ BERT/Transformers Errors

#### Error:
```python
OSError: Can't load model 'distilbert-base-uncased-finetuned-sst-2-english'
```

#### Root Cause:
- No internet to download model
- Corrupted cache
- Insufficient disk space

#### Solution:
```bash
# Clear cache
rm -rf ~/.cache/huggingface/

# Reinstall
pip uninstall transformers torch
pip install transformers torch

# Download model manually (first run with internet)
python -c "from transformers import pipeline; pipeline('sentiment-analysis')"
```

**Alternative**: System uses fallback (no BERT needed!)

---

### 6️⃣ CUDA/GPU Errors

#### Error:
```
Failed to create CUDA stream: CUDA_ERROR_UNKNOWN
```

#### Root Cause:
System trying to use GPU but not available.

#### Solution:
**Option 1 - Force CPU**:
```python
# Already done in our code!
# sentiment_analysis.py line 30:
device=-1  # CPU only
```

**Option 2 - Install CPU-only versions**:
```bash
pip uninstall torch tensorflow
pip install torch --index-url https://download.pytorch.org/whl/cpu
pip install tensorflow-cpu
```

---

### 7️⃣ Reddit Fetch Errors

#### Error:
```
Failed to fetch Reddit data: HTTPError 429
```

#### Root Cause:
- Rate limited by Reddit
- No internet connection
- Blocked by firewall

#### Solution:
```python
# Don't fetch - use alternatives:

# Option 1: Use sample data (built-in)
# Click "Use Sample Data" button in app

# Option 2: Upload saved JSON
# Save data once:
# https://www.reddit.com/r/NepalStock/.json
# Then upload file

# Option 3: Manual download
import requests
r = requests.get('https://www.reddit.com/r/NepalStock/.json')
with open('r_nepalstock.json', 'w') as f:
    f.write(r.text)
```

---

### 8️⃣ Streamlit Port Errors

#### Error:
```
OSError: [Errno 48] Address already in use
```

#### Root Cause:
Port 8501 already in use.

#### Solution:
```bash
# Option 1: Kill existing process
lsof -ti:8501 | xargs kill -9

# Option 2: Use different port
streamlit run app.py --server.port=8502

# Option 3: Find and kill manually
ps aux | grep streamlit
kill -9 <PID>
```

---

### 9️⃣ Memory Errors

#### Error:
```
MemoryError: Unable to allocate array
```

#### Root Cause:
Not enough RAM for large datasets/models.

#### Solutions:

**Reduce Data:**
```python
# In sidebar, select shorter period:
# "1 Month" instead of "All Data"
```

**Use Lighter Model:**
```python
# Use Random Forest instead of LSTM
# Random Forest uses ~10x less memory
```

**Increase System Memory:**
```bash
# Close other applications
# Restart Python kernel
# Reduce prediction horizon (7 days instead of 60)
```

---

### 🔟 Prediction Accuracy Issues

#### Error:
```
Prediction seems wrong/unrealistic
```

#### Root Cause:
- Insufficient training data
- Volatile stock
- Model overfitting

#### Solutions:

**1. Use More Data:**
```python
# Select "2 Years" or "All Data" instead of "1 Month"
```

**2. Try Different Model:**
```python
# LSTM: Best for trending stocks
# XGBoost: Best for volatile stocks
# Random Forest: Balanced
```

**3. Validate Results:**
```python
# Check RMSE and R² scores
# Low R² (< 0.5) = poor model fit
# Try different model
```

---

## 🔍 Diagnostic Commands

### Check Python Version
```bash
python --version
# Should be 3.8 or higher
```

### Check Installed Packages
```bash
pip list | grep -E 'streamlit|pandas|numpy|plotly|sklearn|tensorflow|transformers|torch|xgboost'
```

### Check File Structure
```bash
ls -la
# Should see: app.py, data_loader.py, etc.

ls -la clean_OHLC/
# Should see: NABIL.csv, NICA.csv, etc.
```

### Test Imports
```python
# Test core imports
python -c "import streamlit; print('Streamlit OK')"
python -c "import pandas; print('Pandas OK')"
python -c "import numpy; print('Numpy OK')"
python -c "import plotly; print('Plotly OK')"
python -c "from sklearn.ensemble import RandomForestRegressor; print('Sklearn OK')"

# Test optional imports
python -c "import tensorflow; print('TensorFlow OK')" || echo "TensorFlow not installed (optional)"
python -c "import transformers; print('Transformers OK')" || echo "Transformers not installed (optional)"
python -c "import xgboost; print('XGBoost OK')" || echo("XGBoost not installed (optional)"
```

### Test Data Loading
```python
python -c "from data_loader import StockDataLoader; loader = StockDataLoader(); print(loader.get_available_stocks())"
```

---

## 🚨 Emergency Fixes

### Nuclear Option: Fresh Install

If nothing works:

```bash
# 1. Create new virtual environment
python -m venv nepse_env
source nepse_env/bin/activate  # On Windows: nepse_env\Scripts\activate

# 2. Install core only
pip install streamlit pandas numpy plotly scikit-learn requests

# 3. Test basic app
streamlit run app.py

# 4. Add optional features one by one
pip install tensorflow
# Test
pip install transformers torch
# Test
pip install xgboost
# Test
```

---

## 📞 Still Having Issues?

### Before Asking for Help:

1. ✅ Read this entire guide
2. ✅ Check README.md
3. ✅ Review code comments
4. ✅ Test with sample data
5. ✅ Verify dependencies

### When Reporting Issues:

Include:
- Python version: `python --version`
- OS: Windows/Mac/Linux
- Error message (full traceback)
- Steps to reproduce
- What you tried already

---

## 💡 Pro Tips

### Avoid Future Issues:

1. **Use Virtual Environments**
   ```bash
   python -m venv venv
   source venv/bin/activate
   ```

2. **Keep Dependencies Updated**
   ```bash
   pip install --upgrade streamlit pandas numpy
   ```

3. **Test After Each Change**
   ```bash
   # Don't install all at once
   # Install → Test → Install next → Test
   ```

4. **Use Version Control**
   ```bash
   git init
   git add .
   git commit -m "Working version"
   ```

5. **Document Your Setup**
   ```bash
   pip freeze > my_requirements.txt
   ```

---

**Remember: The system is designed to work even without optional dependencies!**

If TensorFlow/BERT don't work, you still have:
- ✅ Technical Analysis
- ✅ Random Forest Prediction
- ✅ Rule-based Sentiment

**Happy Debugging! 🔧**
