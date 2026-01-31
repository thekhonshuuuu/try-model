"""
NEPSE Stock Intelligence Platform
Production-grade offline stock prediction system with sentiment analysis
"""

import streamlit as st
import os
import sys

# Check system capabilities
TENSORFLOW_AVAILABLE = False
TRANSFORMERS_AVAILABLE = False

try:
    import tensorflow as tf
    TENSORFLOW_AVAILABLE = True
except ImportError:
    pass

try:
    from transformers import pipeline
    TRANSFORMERS_AVAILABLE = True
except ImportError:
    pass

# Core imports
from data_loader import load_stock_data, validate_ticker, get_latest_price, CLEAN_OHLC_DIR
from preprocess import preprocess_data, calculate_technical_indicators
from model import load_or_train_model
from predictor import predict_future_price

# Sentiment analysis (conditional)
if TRANSFORMERS_AVAILABLE:
    try:
        from sentiment.sentiment_ui import display_sentiment_analysis
    except:
        TRANSFORMERS_AVAILABLE = False

# Page configuration
st.set_page_config(
    page_title="NEPSE Intelligence Platform",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS
st.markdown("""
<style>
    /* Landing Page Gradient */
    .landing-container {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 80px 20px;
        border-radius: 15px;
        text-align: center;
        color: white;
        margin: 20px 0;
    }
    
    .landing-title {
        font-size: 3.5rem;
        font-weight: 800;
        margin-bottom: 20px;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }
    
    .landing-subtitle {
        font-size: 1.5rem;
        margin-bottom: 40px;
        opacity: 0.95;
    }
    
    /* Navigation Bar */
    .nav-bar {
        background: #f8f9fa;
        padding: 15px;
        border-radius: 10px;
        margin-bottom: 20px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    
    /* Status badges */
    .status-badge {
        display: inline-block;
        padding: 5px 12px;
        border-radius: 15px;
        font-size: 0.85rem;
        font-weight: 600;
        margin: 5px;
    }
    
    .status-online {
        background: #d4edda;
        color: #155724;
    }
    
    .status-offline {
        background: #f8d7da;
        color: #721c24;
    }
    
    /* Metrics */
    .metric-card {
        background: white;
        padding: 20px;
        border-radius: 10px;
        border-left: 4px solid #667eea;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
        margin: 10px 0;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'page' not in st.session_state:
    st.session_state.page = 'landing'

if 'settings' not in st.session_state:
    st.session_state.settings = {
        'use_tensorflow': TENSORFLOW_AVAILABLE,
        'enable_sentiment': TRANSFORMERS_AVAILABLE,
        'prediction_days': 30
    }


# ===================================
# LANDING PAGE
# ===================================
def show_landing_page():
    """Display landing page with CTA"""
    
    st.markdown("""
    <div class="landing-container">
        <h1 class="landing-title">📊 NEPSE Stock Intelligence Platform</h1>
        <p class="landing-subtitle">Offline AI-Powered Stock Forecasting & Sentiment Analysis</p>
        <p style="font-size: 1.1rem; margin-bottom: 30px;">
            Advanced machine learning models for NEPSE stock prediction<br>
            No internet required • Privacy-first • Real-time analysis
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # Features showcase
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown("### 🔮 Price Prediction")
        st.write("AI models forecast future stock prices using historical patterns")
    
    with col2:
        st.markdown("### 🧠 Sentiment Analysis")
        st.write("Analyze market sentiment from Reddit discussions")
    
    with col3:
        st.markdown("### 📊 Technical Analysis")
        st.write("Advanced indicators and chart patterns")
    
    with col4:
        st.markdown("### 📁 Offline Data")
        st.write("Works entirely with local CSV files")
    
    st.markdown("---")
    
    # System status
    st.markdown("### 🖥️ System Capabilities")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown(f"""
        <div class="status-badge {'status-online' if TENSORFLOW_AVAILABLE else 'status-offline'}">
            🤖 TensorFlow: {'Available' if TENSORFLOW_AVAILABLE else 'Not Installed'}
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="status-badge {'status-online' if TRANSFORMERS_AVAILABLE else 'status-offline'}">
            🧠 Transformers: {'Available' if TRANSFORMERS_AVAILABLE else 'Not Installed'}
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        # Check for data files
        data_available = os.path.exists(CLEAN_OHLC_DIR) and len(os.listdir(CLEAN_OHLC_DIR)) > 0
        st.markdown(f"""
        <div class="status-badge {'status-online' if data_available else 'status-offline'}">
            📁 Data Files: {'Ready' if data_available else 'Missing'}
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # CTA Button
    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button("🚀 Enter Dashboard", type="primary", use_container_width=True):
            st.session_state.page = 'dashboard'
            st.rerun()
    
    # Footer
    st.markdown("---")
    st.caption("⚠️ **Disclaimer:** This system is for educational purposes only. Not financial advice.")


# ===================================
# NAVIGATION BAR
# ===================================
def show_navigation():
    """Display horizontal navigation bar"""
    
    st.markdown('<div class="nav-bar">', unsafe_allow_html=True)
    
    col1, col2, col3, col4, col5, col6 = st.columns([2, 2, 2, 2, 2, 1])
    
    with col1:
        if st.button("📊 Dashboard", use_container_width=True):
            st.session_state.page = 'dashboard'
            st.rerun()
    
    with col2:
        if st.button("🔮 Price Prediction", use_container_width=True):
            st.session_state.page = 'prediction'
            st.rerun()
    
    with col3:
        if st.button("🧠 Sentiment Analysis", use_container_width=True):
            st.session_state.page = 'sentiment'
            st.rerun()
    
    with col4:
        if st.button("📁 Data Overview", use_container_width=True):
            st.session_state.page = 'data'
            st.rerun()
    
    with col5:
        if st.button("⚙️ Settings", use_container_width=True):
            st.session_state.page = 'settings'
            st.rerun()
    
    with col6:
        if st.button("🏠", use_container_width=True):
            st.session_state.page = 'landing'
            st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)


# ===================================
# DASHBOARD PAGE
# ===================================
def show_dashboard():
    """Main dashboard with overview"""
    
    show_navigation()
    
    st.title("📊 Dashboard")
    
    # Get available symbols
    if not os.path.exists(CLEAN_OHLC_DIR):
        st.error(f"Data directory '{CLEAN_OHLC_DIR}' not found!")
        st.info("Please create the directory and add CSV files.")
        return
    
    csv_files = [f.replace('.csv', '') for f in os.listdir(CLEAN_OHLC_DIR) if f.endswith('.csv')]
    
    if not csv_files:
        st.warning("No CSV files found in clean_ohlc/ directory")
        st.info("Add CSV files with format: {SYMBOL}.csv")
        return
    
    st.success(f"📁 {len(csv_files)} stocks available in database")
    
    # Quick stats
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Available Stocks", len(csv_files))
    
    with col2:
        st.metric("ML Models", "2" if TENSORFLOW_AVAILABLE else "1")
    
    with col3:
        sentiment_status = "Online" if TRANSFORMERS_AVAILABLE else "Offline"
        st.metric("Sentiment Analysis", sentiment_status)
    
    st.markdown("---")
    
    # Stock list
    st.subheader("📈 Available Stocks")
    
    # Display in columns
    cols = st.columns(4)
    for i, symbol in enumerate(sorted(csv_files)):
        with cols[i % 4]:
            with st.container():
                st.markdown(f"**{symbol}**")
                
                # Try to get latest price
                try:
                    price = get_latest_price(symbol)
                    if price:
                        st.caption(f"NPR {price:,.2f}")
                except:
                    st.caption("N/A")
    
    st.markdown("---")
    
    # Quick actions
    st.subheader("🚀 Quick Actions")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("Predict Stock Price", use_container_width=True):
            st.session_state.page = 'prediction'
            st.rerun()
    
    with col2:
        if st.button("Analyze Sentiment", use_container_width=True):
            st.session_state.page = 'sentiment'
            st.rerun()
    
    with col3:
        if st.button("View Data", use_container_width=True):
            st.session_state.page = 'data'
            st.rerun()


# ===================================
# PREDICTION PAGE
# ===================================
def show_prediction():
    """Stock price prediction interface"""
    
    show_navigation()
    
    st.title("🔮 Stock Price Prediction")
    
    # Get available symbols
    if not os.path.exists(CLEAN_OHLC_DIR):
        st.error("Data directory not found!")
        return
    
    csv_files = [f.replace('.csv', '') for f in os.listdir(CLEAN_OHLC_DIR) if f.endswith('.csv')]
    
    if not csv_files:
        st.warning("No stocks available")
        return
    
    # Sidebar controls
    with st.sidebar:
        st.header("⚙️ Prediction Settings")
        
        symbol = st.selectbox("Select Stock", sorted(csv_files))
        
        period = st.selectbox(
            "Historical Period",
            ["1y", "2y", "5y", "max"],
            index=1
        )
        
        # Model selection based on availability
        if st.session_state.settings['use_tensorflow'] and TENSORFLOW_AVAILABLE:
            model_options = ["LSTM (Deep Learning)", "Random Forest", "Gradient Boosting"]
        else:
            model_options = ["Random Forest", "Gradient Boosting"]
            if TENSORFLOW_AVAILABLE:
                st.info("💡 TensorFlow available but disabled in settings")
        
        model_type = st.selectbox("Prediction Model", model_options)
        
        days_ahead = st.slider("Prediction Days", 7, 90, 30)
        
        st.markdown("---")
        predict_button = st.button("🚀 Generate Prediction", type="primary", use_container_width=True)
    
    # Main content
    if predict_button:
        with st.spinner("🔄 Loading and analyzing data..."):
            
            progress = st.progress(0)
            status = st.empty()
            
            try:
                # Load data
                status.text("📊 Loading stock data...")
                progress.progress(20)
                
                df = load_stock_data(symbol, period=period)
                
                if df is None or df.empty:
                    st.error("Failed to load data")
                    return
                
                # Preprocess
                status.text("🧹 Preprocessing data...")
                progress.progress(40)
                
                df = preprocess_data(df)
                df = calculate_technical_indicators(df)
                
                # Train/load model
                status.text(f"🤖 Loading {model_type} model...")
                progress.progress(60)
                
                model, scaler = load_or_train_model(df, model_type)
                
                # Predict
                status.text(f"🔮 Predicting {days_ahead} days ahead...")
                progress.progress(80)
                
                result = predict_future_price(model, scaler, df, days_ahead, model_type)
                
                progress.progress(100)
                status.text("✅ Prediction complete!")
                
                progress.empty()
                status.empty()
                
                # Display results
                current_price = df['Close'].iloc[-1]
                predicted_price = result['predicted_price']
                change = predicted_price - current_price
                change_pct = (change / current_price) * 100
                
                # Metrics
                st.markdown("### 📈 Prediction Results")
                
                col1, col2, col3, col4 = st.columns(4)
                
                with col1:
                    st.metric("Current Price", f"NPR {current_price:,.2f}")
                
                with col2:
                    st.metric(
                        "Predicted Price",
                        f"NPR {predicted_price:,.2f}",
                        f"{change_pct:+.2f}%"
                    )
                
                with col3:
                    st.metric("Change", f"NPR {change:+,.2f}")
                
                with col4:
                    trend = "📈 Bullish" if change > 0 else "📉 Bearish"
                    st.metric("Trend", trend)
                
                st.markdown("---")
                
                # Chart
                st.subheader("📊 Price Chart with Prediction")
                
                import plotly.graph_objects as go
                
                fig = go.Figure()
                
                # Historical data
                fig.add_trace(go.Scatter(
                    x=df.index,
                    y=df['Close'],
                    mode='lines',
                    name='Historical Close',
                    line=dict(color='#667eea', width=2)
                ))
                
                # Prediction point
                from datetime import timedelta
                pred_date = df.index[-1] + timedelta(days=days_ahead)
                
                fig.add_trace(go.Scatter(
                    x=[pred_date],
                    y=[predicted_price],
                    mode='markers',
                    name=f'{days_ahead}-Day Prediction',
                    marker=dict(size=15, color='red', symbol='star')
                ))
                
                # Prediction line
                fig.add_trace(go.Scatter(
                    x=[df.index[-1], pred_date],
                    y=[current_price, predicted_price],
                    mode='lines',
                    name='Forecast Trend',
                    line=dict(color='red', width=2, dash='dash')
                ))
                
                fig.update_layout(
                    title=f"{symbol} Price Prediction",
                    xaxis_title="Date",
                    yaxis_title="Price (NPR)",
                    height=500,
                    template='plotly_white',
                    hovermode='x unified'
                )
                
                st.plotly_chart(fig, use_container_width=True)
                
                # Technical details
                with st.expander("📋 Technical Details"):
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.write("**Model Information:**")
                        st.write(f"- Model Type: {model_type}")
                        st.write(f"- Training Data: {len(df)} days")
                        st.write(f"- Prediction Horizon: {days_ahead} days")
                        st.write(f"- Last Data Point: {df.index[-1].strftime('%Y-%m-%d')}")
                    
                    with col2:
                        st.write("**Latest Indicators:**")
                        if 'RSI' in df.columns:
                            st.write(f"- RSI: {df['RSI'].iloc[-1]:.2f}")
                        if 'SMA_20' in df.columns:
                            st.write(f"- SMA(20): NPR {df['SMA_20'].iloc[-1]:,.2f}")
                        if 'Volatility' in df.columns:
                            st.write(f"- Volatility: {df['Volatility'].iloc[-1]:.4f}")
                
                st.warning("⚠️ **Disclaimer:** Predictions are based on historical patterns and should not be considered financial advice.")
                
            except Exception as e:
                st.error(f"❌ Prediction failed: {str(e)}")
                st.exception(e)
    
    else:
        # Show instructions
        st.info("👈 Configure settings in the sidebar and click 'Generate Prediction'")


# ===================================
# SENTIMENT ANALYSIS PAGE
# ===================================
def show_sentiment():
    """Sentiment analysis interface"""
    
    show_navigation()
    
    st.title("🧠 Sentiment Analysis")
    
    if not TRANSFORMERS_AVAILABLE:
        st.error("🚫 Sentiment Analysis Unavailable")
        st.warning("The `transformers` library is not installed.")
        st.info("""
        **To enable sentiment analysis:**
        
        ```bash
        pip install transformers torch
        ```
        
        Then restart the application.
        """)
        return
    
    if not st.session_state.settings['enable_sentiment']:
        st.warning("Sentiment analysis is disabled in settings")
        if st.button("Enable in Settings"):
            st.session_state.page = 'settings'
            st.rerun()
        return
    
    # Display sentiment analysis UI
    display_sentiment_analysis()


# ===================================
# DATA OVERVIEW PAGE
# ===================================
def show_data_overview():
    """Data overview and management"""
    
    show_navigation()
    
    st.title("📁 Data Overview")
    
    if not os.path.exists(CLEAN_OHLC_DIR):
        st.error(f"Data directory '{CLEAN_OHLC_DIR}' not found!")
        return
    
    csv_files = [f for f in os.listdir(CLEAN_OHLC_DIR) if f.endswith('.csv')]
    
    st.success(f"📊 {len(csv_files)} CSV files found")
    
    # Data directory info
    st.subheader("📂 Data Directory")
    st.code(f"Location: {os.path.abspath(CLEAN_OHLC_DIR)}")
    
    st.markdown("---")
    
    # File list
    st.subheader("📋 Available Data Files")
    
    if csv_files:
        # Create DataFrame
        file_info = []
        for file in sorted(csv_files):
            symbol = file.replace('.csv', '')
            path = os.path.join(CLEAN_OHLC_DIR, file)
            
            try:
                df = load_stock_data(symbol, period='max')
                if df is not None:
                    file_info.append({
                        'Symbol': symbol,
                        'Records': len(df),
                        'Date Range': f"{df.index[0].strftime('%Y-%m-%d')} to {df.index[-1].strftime('%Y-%m-%d')}",
                        'Latest Price': f"NPR {df['Close'].iloc[-1]:,.2f}"
                    })
            except:
                file_info.append({
                    'Symbol': symbol,
                    'Records': 'Error',
                    'Date Range': 'N/A',
                    'Latest Price': 'N/A'
                })
        
        st.dataframe(file_info, use_container_width=True, hide_index=True)
        
        # Data preview
        st.markdown("---")
        st.subheader("🔍 Data Preview")
        
        selected_symbol = st.selectbox("Select stock to preview", [f.replace('.csv', '') for f in sorted(csv_files)])
        
        if selected_symbol:
            df = load_stock_data(selected_symbol, period='max')
            
            if df is not None:
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.metric("Total Records", len(df))
                
                with col2:
                    st.metric("Date Range", f"{(df.index[-1] - df.index[0]).days} days")
                
                with col3:
                    st.metric("Columns", len(df.columns))
                
                st.dataframe(df.head(20), use_container_width=True)
    else:
        st.warning("No CSV files found")
        st.info("""
        **To add data:**
        
        1. Create a folder named `clean_ohlc`
        2. Add CSV files with format: `{SYMBOL}.csv`
        3. Each CSV must have columns: Date, Open, High, Low, Close, Volume
        """)


# ===================================
# SETTINGS PAGE
# ===================================
def show_settings():
    """Settings and configuration"""
    
    show_navigation()
    
    st.title("⚙️ Settings")
    
    # System capabilities
    st.subheader("🖥️ System Capabilities")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**TensorFlow (Deep Learning)**")
        if TENSORFLOW_AVAILABLE:
            st.success("✅ Installed and available")
            try:
                import tensorflow as tf
                st.caption(f"Version: {tf.__version__}")
            except:
                pass
        else:
            st.error("❌ Not installed")
            st.caption("Install: `pip install tensorflow`")
    
    with col2:
        st.markdown("**Transformers (Sentiment Analysis)**")
        if TRANSFORMERS_AVAILABLE:
            st.success("✅ Installed and available")
            try:
                import transformers
                st.caption(f"Version: {transformers.__version__}")
            except:
                pass
        else:
            st.error("❌ Not installed")
            st.caption("Install: `pip install transformers torch`")
    
    st.markdown("---")
    
    # Feature toggles
    st.subheader("🎛️ Feature Configuration")
    
    use_tensorflow = st.toggle(
        "Use TensorFlow for predictions",
        value=st.session_state.settings['use_tensorflow'],
        disabled=not TENSORFLOW_AVAILABLE,
        help="Enable LSTM deep learning model (requires TensorFlow)"
    )
    
    enable_sentiment = st.toggle(
        "Enable Sentiment Analysis",
        value=st.session_state.settings['enable_sentiment'],
        disabled=not TRANSFORMERS_AVAILABLE,
        help="Enable Reddit sentiment analysis (requires transformers)"
    )
    
    prediction_days = st.slider(
        "Default Prediction Days",
        7, 90,
        st.session_state.settings['prediction_days']
    )
    
    # Save button
    if st.button("💾 Save Settings", type="primary"):
        st.session_state.settings['use_tensorflow'] = use_tensorflow
        st.session_state.settings['enable_sentiment'] = enable_sentiment
        st.session_state.settings['prediction_days'] = prediction_days
        st.success("✅ Settings saved!")
        st.rerun()
    
    st.markdown("---")
    
    # System info
    st.subheader("ℹ️ System Information")
    
    import sys
    import platform
    
    st.write(f"**Python Version:** {sys.version.split()[0]}")
    st.write(f"**Platform:** {platform.system()} {platform.release()}")
    st.write(f"**Streamlit Version:** {st.__version__}")
    
    # Data directory
    st.write(f"**Data Directory:** `{os.path.abspath(CLEAN_OHLC_DIR)}`")
    st.write(f"**Data Files:** {len([f for f in os.listdir(CLEAN_OHLC_DIR) if f.endswith('.csv')]) if os.path.exists(CLEAN_OHLC_DIR) else 0}")


# ===================================
# MAIN ROUTING
# ===================================
def main():
    """Main application router"""
    
    page = st.session_state.page
    
    if page == 'landing':
        show_landing_page()
    elif page == 'dashboard':
        show_dashboard()
    elif page == 'prediction':
        show_prediction()
    elif page == 'sentiment':
        show_sentiment()
    elif page == 'data':
        show_data_overview()
    elif page == 'settings':
        show_settings()
    else:
        show_landing_page()


if __name__ == "__main__":
    main()
