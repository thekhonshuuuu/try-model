# 🚀 Deployment & Setup Guide

Complete guide to deploying the Enhanced Stock Analysis Platform.

## 📦 What's Included

### Core Files
- `app.py` - Main application with navigation
- `data_loader.py` - Stock data fetching
- `preprocess.py` - Data preprocessing
- `model.py` - ML model management
- `predictor.py` - Price prediction
- `utils.py` - Utility functions

### New Feature Modules ⭐
- `news.py` - News API integration
- `blog.py` - Internal blog system
- `paper_trading.py` - Trading simulator
- `education.py` - Learning center
- `csv_loader.py` - CSV data processing

### Configuration & Docs
- `requirements.txt` - Python dependencies
- `config.json` - Original config
- `config_enhanced.json` - Extended config
- `README_ENHANCED.md` - Complete documentation
- `QUICKSTART_NEW_FEATURES.md` - Quick start guide
- `CSV_LOADER_EXAMPLES.md` - CSV usage examples

### Runtime Files (Auto-created)
- `blog_posts.json` - Blog storage
- `paper_trades.json` - Trading data

## 🔧 Installation Methods

### Method 1: Local Development (Recommended for Testing)

```bash
# 1. Extract all files to a directory
cd stock-analysis-platform

# 2. Create virtual environment (recommended)
python -m venv venv

# Activate on Windows:
venv\Scripts\activate

# Activate on Mac/Linux:
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the application
streamlit run app.py

# App will open at http://localhost:8501
```

### Method 2: Direct Run (Quick Test)

```bash
# Install dependencies globally
pip install -r requirements.txt

# Run directly
streamlit run app.py
```

### Method 3: Docker Deployment

Create `Dockerfile`:
```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

Build and run:
```bash
docker build -t stock-analysis-app .
docker run -p 8501:8501 stock-analysis-app
```

### Method 4: Streamlit Cloud (Free Hosting)

1. Create GitHub repository
2. Push all files
3. Go to https://share.streamlit.io
4. Connect repository
5. Deploy!

**Note**: For Streamlit Cloud, add `secrets.toml` for API keys:
```toml
[news_api]
api_key = "your_newsapi_key_here"
```

## 🔑 API Configuration

### NewsAPI Setup (Optional)

1. **Get API Key**:
   - Visit https://newsapi.org
   - Sign up for free account
   - Copy API key

2. **Configure in App**:
   - Run the app
   - Go to "📰 News & Blogs"
   - Expand "⚙️ Configure News API"
   - Paste your key
   - Save and refresh

3. **Environment Variable** (Production):
   ```bash
   export NEWS_API_KEY="your_key_here"
   ```

### Alternative News Sources

If NewsAPI isn't available, the app works in demo mode with sample news.

To integrate other APIs:
- Edit `news.py`
- Add new API class
- Update `fetch_company_news()` method

## 📁 File Structure Setup

Ensure this directory structure:

```
project/
├── app.py
├── data_loader.py
├── preprocess.py
├── model.py
├── predictor.py
├── utils.py
├── news.py
├── blog.py
├── paper_trading.py
├── education.py
├── csv_loader.py
├── requirements.txt
├── config.json
├── config_enhanced.json
├── README_ENHANCED.md
├── QUICKSTART_NEW_FEATURES.md
├── CSV_LOADER_EXAMPLES.md
├── DEPLOYMENT.md (this file)
└── data/ (optional, for CSV files)
    └── NEPSE131.csv
```

## 🧪 Testing Your Installation

### Test 1: Basic App Launch
```bash
streamlit run app.py
```
Expected: App opens in browser at localhost:8501

### Test 2: Stock Prediction
1. Navigate to "🏠 Stock Prediction"
2. Enter ticker: `AAPL`
3. Click "🚀 Analyze & Predict"
4. Should show prediction after ~30 seconds

### Test 3: Paper Trading
1. Go to "💸 Paper Trading"
2. Buy 10 shares of AAPL
3. Check portfolio shows purchase
4. Verify cash decreased

### Test 4: CSV Loader
1. Navigate to "📊 CSV Data Loader"
2. Upload NEPSE131.csv
3. Select "NEPSE Format"
4. Click "Load Data"
5. Should show data summary

### Test 5: Learning Center
1. Go to "📘 Learning Center"
2. Click through all tabs
3. Select different patterns/indicators
4. Verify content displays

## 🐛 Troubleshooting

### Issue: Module not found

**Solution**:
```bash
pip install -r requirements.txt --upgrade
```

### Issue: Port already in use

**Solution**:
```bash
# Change port
streamlit run app.py --server.port=8502
```

### Issue: TensorFlow installation fails

**For Mac M1/M2**:
```bash
pip install tensorflow-macos
pip install tensorflow-metal
```

**For Windows**:
```bash
pip install tensorflow-cpu
```

### Issue: Paper trading data not saving

**Solution**:
- Check write permissions in directory
- Ensure disk space available
- Try running as administrator (Windows)

### Issue: CSV upload fails

**Solution**:
- Check file encoding (should be UTF-8)
- Verify file size < 50MB
- Ensure CSV has proper headers
- Try "Auto-detect" format option

### Issue: News not loading

**Solution**:
- App runs in demo mode without API key
- Get free API key from newsapi.org
- Check internet connection
- Verify firewall settings

## ⚡ Performance Optimization

### For Large Datasets

Add to start of `app.py`:
```python
import streamlit as st

# Optimize for large data
st.set_page_config(
    page_title="Stock Analysis",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Cache configuration
@st.cache_data(ttl=3600)
def load_large_csv(file_path):
    return pd.read_csv(file_path)
```

### For Faster ML Predictions

In `model.py`, adjust batch size:
```python
# Reduce batch size for faster inference
model.fit(X_train, y_train, 
          batch_size=16,  # Instead of 32
          epochs=10,
          verbose=0)
```

### Memory Management

Clear cache periodically:
```python
# Add button in sidebar
if st.sidebar.button("Clear Cache"):
    st.cache_data.clear()
    st.rerun()
```

## 🔒 Security Best Practices

### 1. API Keys
- Never commit API keys to Git
- Use environment variables
- Add `.env` to `.gitignore`

### 2. Data Storage
- `blog_posts.json` - Safe to commit (public content)
- `paper_trades.json` - Add to `.gitignore` (user data)

### 3. User Input Validation
Already implemented in modules:
- Ticker validation in `data_loader.py`
- Quantity validation in `paper_trading.py`
- File type validation in `csv_loader.py`

## 📊 Monitoring & Logging

### Add Logging (Optional)

Create `logging_config.py`:
```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('app.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)
```

Use in modules:
```python
from logging_config import logger

logger.info("User analyzed stock: AAPL")
logger.error("Failed to fetch data", exc_info=True)
```

### Track Usage

Add analytics (optional):
```python
# In app.py
import json
from datetime import datetime

def log_usage(action, details):
    with open('usage.json', 'a') as f:
        log_entry = {
            'timestamp': datetime.now().isoformat(),
            'action': action,
            'details': details
        }
        f.write(json.dumps(log_entry) + '\n')

# Usage:
log_usage('stock_prediction', {'ticker': 'AAPL'})
```

## 🌐 Production Deployment

### Streamlit Cloud (Easiest)

1. Push to GitHub
2. Go to share.streamlit.io
3. Connect repo
4. Add secrets (API keys)
5. Deploy

**Pros**:
- Free for public apps
- Auto-updates from GitHub
- Built-in HTTPS
- Easy to manage

**Cons**:
- Resource limits
- Public by default
- Limited customization

### Heroku

Create `Procfile`:
```
web: sh setup.sh && streamlit run app.py
```

Create `setup.sh`:
```bash
mkdir -p ~/.streamlit/

echo "\
[server]\n\
port = $PORT\n\
enableCORS = false\n\
headless = true\n\
\n\
" > ~/.streamlit/config.toml
```

Deploy:
```bash
heroku create your-app-name
git push heroku main
```

### AWS EC2

1. Launch EC2 instance (t2.medium recommended)
2. SSH into instance
3. Install dependencies:
```bash
sudo apt update
sudo apt install python3-pip
pip3 install -r requirements.txt
```
4. Run with systemd or screen:
```bash
screen -S streamlit
streamlit run app.py --server.port=8501
```
5. Configure security group (open port 8501)
6. Access via public IP

### Docker + Kubernetes (Advanced)

See Method 3 above for Docker setup.

For Kubernetes:
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: stock-analysis-app
spec:
  replicas: 2
  selector:
    matchLabels:
      app: stock-analysis
  template:
    metadata:
      labels:
        app: stock-analysis
    spec:
      containers:
      - name: app
        image: stock-analysis-app:latest
        ports:
        - containerPort: 8501
```

## 📈 Scaling Considerations

### For High Traffic

1. **Use Redis for caching**:
```bash
pip install redis streamlit-redis
```

2. **Separate ML service**:
- Run model predictions as separate API
- Call from Streamlit via REST
- Scale model service independently

3. **Load balancing**:
- Deploy multiple instances
- Use nginx or AWS ELB
- Session stickiness for state

### Database Integration (Optional)

Replace JSON files with database:

```python
# Install
pip install sqlalchemy

# In paper_trading.py
from sqlalchemy import create_engine
engine = create_engine('sqlite:///trading.db')

# Replace JSON operations with SQL
```

## ✅ Pre-Deployment Checklist

- [ ] All dependencies in requirements.txt
- [ ] No hardcoded API keys
- [ ] Error handling in place
- [ ] Loading states for long operations
- [ ] Mobile-responsive design tested
- [ ] CSV upload size limits set
- [ ] Rate limiting considered
- [ ] User data privacy reviewed
- [ ] Disclaimers visible
- [ ] Documentation complete
- [ ] Backup strategy defined

## 📝 Maintenance

### Regular Updates

```bash
# Update dependencies
pip list --outdated
pip install --upgrade package_name

# Update requirements.txt
pip freeze > requirements.txt
```

### Backup Strategy

```bash
# Backup user data
cp paper_trades.json backups/paper_trades_$(date +%Y%m%d).json
cp blog_posts.json backups/blog_posts_$(date +%Y%m%d).json
```

### Monitoring

- Check logs regularly
- Monitor resource usage
- Track error rates
- Review user feedback

## 🆘 Support & Resources

### Documentation
- [Streamlit Docs](https://docs.streamlit.io)
- [yfinance Docs](https://pypi.org/project/yfinance/)
- [Plotly Docs](https://plotly.com/python/)
- [TensorFlow Docs](https://www.tensorflow.org/)

### Community
- Streamlit Forum: https://discuss.streamlit.io
- Stack Overflow: Tag `streamlit`
- GitHub Issues: For bug reports

### Getting Help
1. Check troubleshooting section
2. Review logs in `app.log`
3. Test individual modules
4. Search documentation
5. Ask in forums with error details

## 🎉 You're Ready to Deploy!

Your enhanced stock analysis platform is ready for deployment. Choose your method and follow the steps above.

**Good luck! 🚀**

---

*Remember to start small, test thoroughly, and scale as needed.*
