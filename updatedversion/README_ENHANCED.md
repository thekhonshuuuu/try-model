# 📈 Enhanced Stock Analysis & Trading Platform

A comprehensive Streamlit application combining AI-powered stock prediction, news aggregation, paper trading simulation, technical analysis education, and historical data analysis.

## 🌟 New Features (Extended Version)

### 1. 📰 News & Blogs Module
- **Live Stock News**: Fetch real-time news using NewsAPI integration
- **Company-Specific News**: Get news for any stock ticker
- **Market-Wide News**: General market updates and trends
- **Internal Blog System**: 
  - Write and publish educational content
  - Markdown support for rich formatting
  - Categories: Education, Strategy, Market Update, Analysis
  - Built-in sample articles for learning

### 2. 💸 Paper Trading Simulator
- **Virtual Capital**: Start with ₹100,000 virtual money
- **Real-Time Prices**: Uses live stock prices via yfinance
- **Complete Trading Functionality**:
  - Buy stocks with quantity and price tracking
  - Sell stocks from your portfolio
  - View profit/loss in real-time
  - Transaction history with timestamps
- **Portfolio Management**:
  - Track multiple positions
  - Calculate P&L percentage
  - View portfolio allocation chart
  - Reset portfolio feature
- **Risk Management**:
  - Prevents buying beyond available cash
  - Validates sell quantities
  - Maintains accurate cost basis

### 3. 📘 Technical Analysis Academy
Comprehensive learning center with four main sections:

#### 🕯️ Candlestick Patterns
- **9 Key Patterns Covered**:
  - Doji (indecision)
  - Hammer (bullish reversal)
  - Shooting Star (bearish reversal)
  - Bullish/Bearish Engulfing
  - Morning/Evening Star
  - Three White Soldiers/Black Crows
- Visual representations with Plotly
- Detailed explanations and trading strategies
- How to identify and trade each pattern

#### 📊 Technical Indicators
- **RSI (Relative Strength Index)**:
  - Overbought/oversold levels
  - Divergence trading
  - Trend confirmation
- **MACD**:
  - Crossover signals
  - Zero line interpretation
  - Histogram analysis
- **Moving Averages**:
  - SMA vs EMA
  - Golden/Death Cross
  - Dynamic support/resistance
- **Bollinger Bands**:
  - Volatility measurement
  - Squeeze and breakout patterns
  - Band bounce strategy
- **Volume Analysis**:
  - Volume-price relationships
  - Volume confirmation
  - Spike interpretation

#### 📈 Trading Strategies
- **Trend Following**: How to ride trends effectively
- **Swing Trading**: Entry and exit timing
- **Breakout Trading**: Identifying and trading breakouts
- **Support & Resistance**: Key level trading
- **Risk Management**: Position sizing, stop-loss, take-profit

#### 🎯 Step-by-Step Analysis Guide
Complete workflow for analyzing any stock:
1. Market context assessment
2. Trend identification
3. Momentum confirmation
4. Entry point selection
5. Exit planning
6. Trade review and learning

### 4. 📊 CSV Historical Data Loader
- **Multiple Format Support**:
  - NEPSE format (2012-2020 transactions)
  - Standard OHLCV format
  - Auto-detection for custom formats
- **Data Processing**:
  - Automatic OHLCV conversion
  - Date range filtering
  - Symbol-based filtering
- **Visualization**:
  - Candlestick charts
  - Volume analysis
  - Price distribution
  - Returns histogram
- **Statistical Analysis**:
  - Descriptive statistics
  - Return metrics
  - Volatility calculations
- **Export Functionality**: Download filtered data

### 5. 🎯 Original Stock Prediction Features (Enhanced)
- AI-powered 30-day price forecasting
- Multiple ML models (LSTM, Random Forest, Gradient Boosting)
- Technical indicator analysis (SMA, EMA, RSI)
- Interactive visualizations
- Real-time data fetching

## 🚀 Installation

```bash
# Clone the repository
git clone <repository-url>
cd stock-analysis-platform

# Install dependencies
pip install -r requirements.txt

# Run the application
streamlit run app.py
```

## 📋 Requirements

```
streamlit==1.31.0
pandas==2.1.4
numpy==1.26.3
yfinance==0.2.36
scikit-learn==1.4.0
tensorflow==2.15.0
plotly==5.18.0
matplotlib==3.8.2
python-dateutil==2.8.2
requests==2.31.0
```

## 🎮 Usage Guide

### Stock Prediction
1. Navigate to "🏠 Stock Prediction"
2. Enter a stock ticker (e.g., AAPL, TSLA)
3. Select historical data period
4. Choose prediction model
5. Click "🚀 Analyze & Predict"

### News & Blogs
1. Go to "📰 News & Blogs"
2. **News Tab**: 
   - View company-specific news (after analyzing a stock)
   - Check general market news
   - Configure NewsAPI key (optional)
3. **Blog Tab**:
   - Read educational articles
   - Filter by category
   - Write new posts (admin mode)

### Paper Trading
1. Navigate to "💸 Paper Trading"
2. **Trade Tab**:
   - Enter ticker and quantity
   - Buy or sell stocks
   - View real-time prices
3. **Portfolio Tab**:
   - Monitor holdings
   - Track P&L
   - View allocation chart
4. **History Tab**:
   - Review all transactions
   - Analyze trading patterns

### Learning Center
1. Go to "📘 Learning Center"
2. Explore four sections:
   - Learn candlestick patterns
   - Understand technical indicators
   - Study trading strategies
   - Follow step-by-step guide

### CSV Data Loader
1. Navigate to "📊 CSV Data Loader"
2. Upload CSV file
3. Select format type
4. Click "Load Data"
5. Explore three tabs:
   - Preview and filter data
   - Visualize with charts
   - Analyze statistics

## 📁 Project Structure

```
.
├── app.py                  # Main application with navigation
├── data_loader.py          # Stock data fetching (yfinance)
├── preprocess.py           # Data preprocessing
├── model.py                # ML model training
├── predictor.py            # Price prediction logic
├── utils.py                # Utility functions
├── news.py                 # News API integration ⭐ NEW
├── blog.py                 # Internal blog system ⭐ NEW
├── paper_trading.py        # Trading simulator ⭐ NEW
├── education.py            # Learning modules ⭐ NEW
├── csv_loader.py           # CSV data processing ⭐ NEW
├── requirements.txt        # Python dependencies
├── config.json             # Configuration settings
├── blog_posts.json         # Blog storage (auto-created)
└── paper_trades.json       # Trading data (auto-created)
```

## 🔧 Configuration

### NewsAPI Setup (Optional)
1. Get free API key from https://newsapi.org
2. Enter key in News section
3. Enables live news fetching

### Paper Trading Data
- Stored in `paper_trades.json`
- Automatically created on first trade
- Persists between sessions
- Can be reset anytime

### Blog Posts
- Stored in `blog_posts.json`
- Includes 3 default educational posts
- Add custom posts via UI
- Markdown formatting supported

### CSV Data
- Supports NEPSE transaction format
- Handles standard OHLCV format
- Auto-detects column mappings
- Temporary processing in `/tmp`

## ⚠️ Important Disclaimers

1. **Not Financial Advice**: This application is for educational purposes only
2. **Paper Trading**: Uses virtual money - real trading carries risk
3. **Predictions**: ML predictions are estimates, not guarantees
4. **News**: External news sources may have biases
5. **Data Accuracy**: Always verify data from multiple sources

## 🎓 Educational Value

This platform serves as:
- **Learning Lab**: Understand technical analysis without risk
- **Strategy Testing**: Backtest ideas with paper trading
- **Skill Building**: Practice analysis workflow
- **Knowledge Base**: Access curated educational content
- **Data Analysis**: Work with historical datasets

## 🤝 Contributing

Contributions welcome! Areas for enhancement:
- Additional technical indicators
- More candlestick patterns
- Backtesting engine
- Strategy comparison tools
- Social features (sharing trades/ideas)
- Mobile optimization

## 📝 License

This project is provided as-is for educational purposes.

## 🙏 Acknowledgments

- **Streamlit**: Excellent web framework
- **yfinance**: Real-time stock data
- **NewsAPI**: News aggregation
- **Plotly**: Interactive visualizations
- **TensorFlow/Scikit-learn**: ML models

## 📞 Support

For issues, questions, or suggestions:
- Open an issue on GitHub
- Check documentation
- Review example usage

---

**Built with ❤️ for traders and learners**

Transform from simple prediction dashboard to comprehensive trading education platform!
