# 📊 NEPSE Stock Intelligence Platform

**Production-grade offline stock prediction system with AI-powered forecasting and sentiment analysis**

---

## 🌟 Features

### 🔮 Price Prediction
- **Multiple ML Models**: LSTM (Deep Learning), Random Forest, Gradient Boosting
- **Flexible Forecasting**: Predict 7-90 days ahead
- **Technical Indicators**: RSI, MACD, Moving Averages, Bollinger Bands
- **Interactive Charts**: Visualize historical data and predictions

### 🧠 Sentiment Analysis
- **Reddit Analysis**: Analyze r/nepalstock sentiment
- **BERT-Based**: Advanced transformer models for accurate sentiment
- **Keyword Extraction**: Identify bullish/bearish terms
- **Timeline Tracking**: Monitor sentiment trends over time

### 📊 Modern UI
- **Landing Page**: Professional gradient-based welcome screen
- **Horizontal Navigation**: Easy access to all features
- **Responsive Design**: Works on desktop and mobile
- **Real-time Updates**: Live status indicators

### 🔧 Technical Excellence
- **100% Offline**: No internet required after installation
- **Optional Dependencies**: Install only features you need
- **Graceful Fallbacks**: System never crashes due to missing libraries
- **Production Ready**: Clean architecture, proper error handling

---

## 🚀 Quick Start

### 1. Installation

```bash
# Clone repository
git clone <repository-url>
cd nepse-intelligence

# Install core dependencies
pip install -r requirements.txt

# Optional: Install TensorFlow for LSTM models
pip install tensorflow

# Optional: Install transformers for sentiment analysis
pip install transformers torch
```

### 2. Prepare Data

```bash
# Create data directory
mkdir clean_ohlc

# Add your CSV files
# Format: clean_ohlc/NABIL.csv
# Columns: Date, Open, High, Low, Close, Volume
```

### 3. Run Application

```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

---

## 📁 Project Structure

```
nepse-intelligence/
│
├── app.py                  # Main application with navigation
├── data_loader.py          # CSV data loading (no yfinance)
├── preprocess.py           # Data preprocessing & indicators
├── model.py                # ML models (optional TensorFlow)
├── predictor.py            # Price prediction logic
├── utils.py                # Utility functions
│
├── sentiment/              # Sentiment analysis module
│   ├── __init__.py
│   ├── reddit_parser.py    # JSON/CSV parsing
│   ├── sentiment_model.py  # BERT sentiment analyzer
│   └── sentiment_ui.py     # Streamlit interface
│
├── clean_ohlc/             # Stock data directory
│   ├── NABIL.csv
│   ├── NICA.csv
│   └── ...
│
└── requirements.txt        # Dependencies
```

---

## 🎯 Usage Guide

### Stock Price Prediction

1. **Navigate** to "🔮 Price Prediction"
2. **Select** stock from dropdown
3. **Choose** historical period and model type
4. **Set** prediction horizon (7-90 days)
5. **Click** "Generate Prediction"

**Result**: View predicted price, change percentage, and interactive chart

### Sentiment Analysis

1. **Navigate** to "🧠 Sentiment Analysis"
2. **Upload** Reddit JSON or CSV file
   - Or use sample data for testing
3. **View** sentiment distribution and trends
4. **Analyze** bullish/bearish keywords
5. **Export** results to CSV

### Data Management

1. **Navigate** to "📁 Data Overview"
2. **View** all available stocks
3. **Preview** individual stock data
4. **Check** data quality and date ranges

---

## ⚙️ Configuration

### Settings Page

Access via "⚙️ Settings" to configure:

- **TensorFlow**: Enable/disable LSTM models
- **Sentiment Analysis**: Toggle Reddit analysis
- **Prediction Horizon**: Set default days
- **View System Info**: Check installed libraries

### CSV Data Format

Your CSV files must follow this structure:

```csv
Date,Open,High,Low,Close,Volume
2024-01-01,1850,1875,1840,1865,125000
2024-01-02,1865,1890,1860,1880,142000
```

**Requirements:**
- `Date` column in YYYY-MM-DD format
- OHLCV (Open, High, Low, Close, Volume) columns
- Trading days only (no weekends/holidays)
- Sorted by date (oldest to newest)

---

## 🔧 Technical Details

### Optional Dependencies

The system uses **graceful degradation**:

| Feature | Required Library | Fallback |
|---------|-----------------|----------|
| LSTM Models | TensorFlow | Random Forest |
| Sentiment Analysis | Transformers | Rule-based |
| All Other Features | Always Available | N/A |

### Model Performance

**LSTM (Deep Learning)**
- Best for: Long-term trends
- Training time: ~30-60 seconds
- Accuracy: High on trending stocks

**Random Forest**
- Best for: Volatile stocks
- Training time: ~5-10 seconds
- Accuracy: Balanced

**Gradient Boosting**
- Best for: Complex patterns
- Training time: ~10-20 seconds
- Accuracy: High on established stocks

---

## ⚠️ Important Notes

### Disclaimers

1. **Not Financial Advice**: This tool is for educational purposes only
2. **Past Performance**: Does not guarantee future results
3. **Risk Warning**: Stock trading involves significant risk
4. **Data Accuracy**: Always verify data from multiple sources

### Limitations

- **Offline Only**: Cannot fetch live market data
- **Historical Data**: Predictions based on past patterns only
- **Model Limitations**: No model is 100% accurate
- **Sentiment Lag**: Reddit sentiment may lag actual market moves

---

**Built with ❤️ for NEPSE traders and learners**

*Transform from basic prediction to comprehensive intelligence platform!*
