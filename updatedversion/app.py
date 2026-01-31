"""
Stock Analysis & 30-Day Price Prediction App
Enhanced Streamlit application with News, Paper Trading, Learning Center, and CSV Data Support
"""

# =============================
# IMPORTS
# =============================
import streamlit as st
import time
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

from data_loader import load_stock_data, validate_ticker
from preprocess import preprocess_data, calculate_technical_indicators
from model import load_or_train_model
from predictor import predict_future_price

# New modules
from news import display_news_section
from blog import display_blog_section
from paper_trading import display_paper_trading
from education import display_education_section
from csv_loader import display_csv_loader


# =============================
# STOCK PREDICTION FUNCTION
# =============================
def display_stock_prediction_page(analyze_button, stock_symbol, data_period, model_type):

    # ---------- Landing page ----------
    if not analyze_button:
        st.markdown("""
        ### 🎯 How It Works
        1. Enter a stock ticker (AAPL, TSLA, MSFT)
        2. Choose data period & model
        3. Click **Analyze & Predict**
        4. View charts, indicators & forecast
        """)

        st.markdown("### 💡 Popular Stocks")
        cols = st.columns(4)
        cols[0].info("**AAPL**\nApple")
        cols[1].info("**TSLA**\nTesla")
        cols[2].info("**GOOGL**\nAlphabet")
        cols[3].info("**MSFT**\nMicrosoft")
        return

    # ---------- Validation ----------
    if not stock_symbol:
        st.error("⚠️ Please enter a stock ticker symbol")
        return

    progress = st.progress(0)
    status = st.empty()

    try:
        # Step 1: Validate ticker
        status.text("🔍 Validating ticker...")
        progress.progress(10)
        time.sleep(0.3)

        if not validate_ticker(stock_symbol):
            st.error(f"❌ Invalid ticker: {stock_symbol}")
            return

        # Step 2: Load data
        status.text("📊 Fetching stock data...")
        progress.progress(25)
        df = load_stock_data(stock_symbol, period=data_period)

        if df is None or df.empty:
            st.error("❌ No data received")
            return

        # Step 3: Preprocess
        status.text("🧹 Preprocessing data...")
        progress.progress(40)
        df = preprocess_data(df)

        # Step 4: Indicators
        status.text("🔧 Calculating indicators...")
        progress.progress(55)
        df = calculate_technical_indicators(df)

        # Step 5: Model
        status.text("🤖 Loading model...")
        progress.progress(70)
        model, scaler = load_or_train_model(df, model_type)

        # Step 6: Prediction
        status.text("🔮 Predicting 30-day price...")
        progress.progress(90)
        result = predict_future_price(model, scaler, df, 30, model_type)

        progress.progress(100)
        status.text("✅ Done")
        time.sleep(0.3)

        progress.empty()
        status.empty()

        # ---------- Results ----------
        st.session_state["last_analyzed_ticker"] = stock_symbol

        current_price = df["Close"].iloc[-1]
        predicted_price = result["predicted_price"]
        delta = predicted_price - current_price
        delta_pct = (delta / current_price) * 100

        st.markdown(f"""
        <div style="background:#667eea;padding:25px;border-radius:12px;color:white;text-align:center">
            <h2>30-Day Prediction</h2>
            <h1>${predicted_price:.2f}</h1>
            <h3>{delta:+.2f} ({delta_pct:+.2f}%)</h3>
        </div>
        """, unsafe_allow_html=True)

        # ---------- Metrics ----------
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Current Price", f"${current_price:.2f}")
        c2.metric("Change", f"${delta:.2f}", f"{delta_pct:.2f}%")
        c3.metric("Model", model_type)
        c4.metric("Trend", "📈 Bullish" if delta > 0 else "📉 Bearish")

        # ---------- Charts ----------
        tab1, tab2, tab3 = st.tabs(["📊 Price", "📈 Indicators", "📋 Data"])

        with tab1:
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=df.index, y=df["Close"], name="Close"))
            fig.add_trace(go.Scatter(
                x=[result["prediction_date"]],
                y=[predicted_price],
                mode="markers",
                marker=dict(size=12, color="red"),
                name="Prediction"
            ))
            fig.update_layout(height=450, template="plotly_white")
            st.plotly_chart(fig, use_container_width=True)

        with tab2:
            fig = make_subplots(rows=2, cols=1, shared_xaxes=True)
            fig.add_trace(go.Scatter(x=df.index, y=df["Close"], name="Close"), 1, 1)
            if "RSI" in df:
                fig.add_trace(go.Scatter(x=df.index, y=df["RSI"], name="RSI"), 2, 1)
            fig.update_layout(height=500)
            st.plotly_chart(fig, use_container_width=True)

        with tab3:
            st.dataframe(df.tail(15), use_container_width=True)

        st.warning("⚠️ Educational purpose only. Not financial advice.")

    except Exception as e:
        st.error("❌ Unexpected error")
        st.exception(e)


# =============================
# PAGE CONFIG
# =============================
st.set_page_config(
    page_title="Stock Price Predictor",
    page_icon="📈",
    layout="wide"
)

st.markdown("<h1 style='text-align:center'>📈 Stock Price Predictor</h1>", unsafe_allow_html=True)

# =============================
# SIDEBAR
# =============================
with st.sidebar:
    page = st.radio(
        "Navigate",
        [
            "🏠 Stock Prediction",
            "📰 News & Blogs",
            "💸 Paper Trading",
            "📘 Learning Center",
            "📊 CSV Data Loader"
        ]
    )

    if page == "🏠 Stock Prediction":
        stock_symbol = st.text_input("Ticker", "AAPL").upper()
        data_period = st.selectbox("Period", ["1y", "2y", "5y", "max"], index=1)
        model_type = st.selectbox(
            "Model",
            ["LSTM (Deep Learning)", "Random Forest", "Gradient Boosting"]
        )
        analyze_button = st.button("🚀 Analyze & Predict", use_container_width=True)
    else:
        analyze_button = False
        stock_symbol = None
        data_period = "1y"
        model_type = "LSTM (Deep Learning)"


# =============================
# ROUTING
# =============================
if page == "🏠 Stock Prediction":
    display_stock_prediction_page(analyze_button, stock_symbol, data_period, model_type)

elif page == "📰 News & Blogs":
    t1, t2 = st.tabs(["📰 News", "📝 Blog"])
    with t1:
        display_news_section(st.session_state.get("last_analyzed_ticker"))
    with t2:
        display_blog_section()

elif page == "💸 Paper Trading":
    display_paper_trading()

elif page == "📘 Learning Center":
    display_education_section()

elif page == "📊 CSV Data Loader":
    display_csv_loader()
