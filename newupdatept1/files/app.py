"""
NEPSE Stock Intelligence Platform
Complete stock analysis, prediction, and sentiment system
"""

# =========================
# CORE IMPORTS
# =========================
import streamlit as st
import pandas as pd
import os
import sys
import warnings
warnings.filterwarnings("ignore")

# =========================
# PATH FIX
# =========================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE_DIR)

# =========================
# OPTIONAL DEPENDENCIES
# =========================
TRANSFORMERS_AVAILABLE = False
TENSORFLOW_AVAILABLE = False
XGBOOST_AVAILABLE = False

try:
    from transformers import pipeline
    import torch
    TRANSFORMERS_AVAILABLE = True
except Exception:
    pass

try:
    import tensorflow as tf
    TENSORFLOW_AVAILABLE = True
except Exception:
    pass

try:
    import xgboost as xgb
    XGBOOST_AVAILABLE = True
except Exception:
    pass

# =========================
# PROJECT MODULES
# =========================
from data_loader import StockDataLoader
from technical_analysis import TechnicalAnalyzer
from prediction_engine import StockPredictor
from sentiment_analysis import RedditSentimentAnalyzer

# =========================
# STREAMLIT CONFIG
# =========================
st.set_page_config(
    page_title="NEPSE Stock Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================
# CSS
# =========================
st.markdown("""
<style>
.main-header {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    padding: 20px;
    border-radius: 10px;
    color: white;
    text-align: center;
    margin-bottom: 20px;
}
</style>
""", unsafe_allow_html=True)

# =========================
# SESSION STATE
# =========================
if "selected_stock" not in st.session_state:
    st.session_state.selected_stock = None

# =========================
# MAIN
# =========================
def main():

    st.markdown("""
    <div class="main-header">
        <h1>📊 NEPSE Stock Intelligence Platform</h1>
        <p>AI-Powered Stock Analysis • Prediction • Sentiment</p>
    </div>
    """, unsafe_allow_html=True)

    # ---------- SIDEBAR ----------
    with st.sidebar:
        st.header("⚙️ Configuration")

        loader = StockDataLoader()
        stocks = loader.get_available_stocks()

        if not stocks:
            st.error("No stock CSVs found in clean_OHLC/")
            st.stop()

        symbol = st.selectbox("📈 Select Stock", stocks)
        st.session_state.selected_stock = symbol

        period_map = {
            "1 Month": 30,
            "3 Months": 90,
            "6 Months": 180,
            "1 Year": 365,
            "2 Years": 730,
            "All Data": None
        }

        period_label = st.selectbox("📅 Time Period", period_map.keys(), index=4)
        days = period_map[period_label]

        st.markdown("---")
        st.subheader("🖥 System Status")

        st.write(f"Stocks: {len(stocks)}")
        st.write(f"{'✅' if TENSORFLOW_AVAILABLE else '❌'} TensorFlow")
        st.write(f"{'✅' if XGBOOST_AVAILABLE else '❌'} XGBoost")
        st.write(f"{'✅' if TRANSFORMERS_AVAILABLE else '❌'} BERT")

    # ---------- TABS ----------
    tab1, tab2, tab3 = st.tabs([
        "📈 Technical Analysis",
        "🤖 Price Prediction",
        "🧠 Sentiment Analysis"
    ])

    with tab1:
        display_technical_analysis(symbol, days)

    with tab2:
        display_prediction(symbol, days)

    with tab3:
        display_sentiment_analysis(symbol)

# =========================
# TECHNICAL ANALYSIS
# =========================
def display_technical_analysis(symbol, days):

    st.subheader(f"📈 Technical Analysis: {symbol}")

    loader = StockDataLoader()
    df = loader.load_stock_data(symbol, days)

    if df is None or df.empty:
        st.error("No data available")
        return

    analyzer = TechnicalAnalyzer(df)
    df = analyzer.calculate_all_indicators()

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Close", f"NPR {df['Close'].iloc[-1]:,.2f}")
    c2.metric("Volume", f"{df['Volume'].iloc[-1]:,.0f}")
    c3.metric("RSI", f"{df.get('RSI', pd.Series([0])).iloc[-1]:.2f}")
    c4.metric("Volatility", f"{df.get('Volatility', pd.Series([0])).iloc[-1]:.4f}")

    import plotly.graph_objects as go

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=df.index, y=df["Close"], name="Close"))

    if "SMA_20" in df:
        fig.add_trace(go.Scatter(x=df.index, y=df["SMA_20"], name="SMA 20"))

    fig.update_layout(height=450)
    st.plotly_chart(fig, width="stretch")

    st.dataframe(
        df.tail(20).sort_index(ascending=False),
        width="stretch",
        hide_index=True
    )

# =========================
# PREDICTION
# =========================
def display_prediction(symbol, days):

    st.subheader(f"🤖 Price Prediction: {symbol}")

    loader = StockDataLoader()
    df = loader.load_stock_data(symbol, days)

    if df is None or df.empty:
        st.error("No data available")
        return

    model_choices = []
    if TENSORFLOW_AVAILABLE:
        model_choices.append("LSTM")
    if XGBOOST_AVAILABLE:
        model_choices.append("XGBoost")
    model_choices.append("Random Forest")

    model_type = st.selectbox("Model", model_choices)
    horizon = st.slider("Prediction Days", 7, 60, 30)

    if st.button("🚀 Run Prediction", width="stretch"):

        with st.spinner("Training model..."):
            analyzer = TechnicalAnalyzer(df)
            df = analyzer.calculate_all_indicators()

            predictor = StockPredictor(df, model_type)
            predictor.prepare_data()
            predictor.train_model()
            result = predictor.predict_future(horizon)

        st.success("Prediction complete")

        st.metric(
            "Predicted Price",
            f"NPR {result['predicted_price']:,.2f}"
        )

# =========================
# SENTIMENT
# =========================
def display_sentiment_analysis(symbol):

    st.subheader("🧠 Sentiment Analysis")

    if not TRANSFORMERS_AVAILABLE:
        st.error("Transformers not installed")
        return

    analyzer = RedditSentimentAnalyzer()

    if st.button("🔄 Fetch Reddit Data", width="stretch"):
        analyzer.fetch_reddit_data()

    df = analyzer.get_data()

    if df is None or df.empty:
        st.info("No sentiment data")
        return

    with st.spinner("Analyzing sentiment..."):
        df = analyzer.analyze_sentiment(df)
        stock_sentiments = analyzer.extract_stock_sentiment(df)

    if symbol in stock_sentiments:
        data = stock_sentiments[symbol]
        st.metric("Mentions", data["mentions"])
        st.metric("Avg Sentiment", f"{data['avg_sentiment']:.2f}")
        st.metric("Rating", f"{data['emoji']} {data['rating']}")

    if stock_sentiments:
        sentiment_df = pd.DataFrame([
            {
                "Stock": k,
                "Mentions": v["mentions"],
                "Avg Sentiment": v["avg_sentiment"],
                "Rating": f"{v['emoji']} {v['rating']}"
            }
            for k, v in stock_sentiments.items()
        ]).sort_values("Avg Sentiment", ascending=False)

        st.dataframe(sentiment_df, width="stretch", hide_index=True)

# =========================
# ENTRY
# =========================
if __name__ == "__main__":
    main()

