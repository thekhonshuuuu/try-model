"""
Education Module - Technical Analysis Learning & Guidance
"""

import streamlit as st
import plotly.graph_objects as go
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def display_education_section():
    """Display technical analysis education section"""
    st.header("📘 Technical Analysis Academy")
    
    st.markdown("""
    Learn the fundamentals of technical analysis and chart reading. 
    Master these concepts to make informed trading decisions!
    """)
    
    # Create tabs for different learning sections
    tab1, tab2, tab3, tab4 = st.tabs([
        "🕯️ Candlestick Patterns",
        "📊 Technical Indicators",
        "📈 Trading Strategy",
        "🎯 Step-by-Step Guide"
    ])
    
    with tab1:
        display_candlestick_patterns()
    
    with tab2:
        display_indicator_guide()
    
    with tab3:
        display_trading_strategies()
    
    with tab4:
        display_analysis_workflow()


def display_candlestick_patterns():
    """Display candlestick pattern education"""
    st.subheader("🕯️ Understanding Candlestick Patterns")
    
    st.markdown("""
    Candlestick patterns are visual representations of price movements that help predict future price action.
    Each candlestick shows four key prices: Open, High, Low, and Close (OHLC).
    """)
    
    # Pattern selector
    pattern = st.selectbox(
        "Select a pattern to learn:",
        [
            "Doji",
            "Hammer",
            "Shooting Star",
            "Bullish Engulfing",
            "Bearish Engulfing",
            "Morning Star",
            "Evening Star",
            "Three White Soldiers",
            "Three Black Crows"
        ]
    )
    
    # Display pattern information
    if pattern == "Doji":
        display_doji_pattern()
    elif pattern == "Hammer":
        display_hammer_pattern()
    elif pattern == "Shooting Star":
        display_shooting_star_pattern()
    elif pattern == "Bullish Engulfing":
        display_bullish_engulfing_pattern()
    elif pattern == "Bearish Engulfing":
        display_bearish_engulfing_pattern()
    elif pattern == "Morning Star":
        display_morning_star_pattern()
    elif pattern == "Evening Star":
        display_evening_star_pattern()
    elif pattern == "Three White Soldiers":
        display_three_white_soldiers_pattern()
    elif pattern == "Three Black Crows":
        display_three_black_crows_pattern()


def display_doji_pattern():
    """Display Doji pattern information"""
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
        ### Doji - The Indecision Candle
        
        **What it looks like:**
        - Very small body (open ≈ close)
        - Long wicks on both sides
        - Resembles a cross or plus sign
        
        **What it means:**
        - Market indecision
        - Balance between buyers and sellers
        - Potential trend reversal when at extremes
        
        **How to trade:**
        1. Look for Doji at trend tops or bottoms
        2. Wait for confirmation (next candle)
        3. Enter in direction of confirmation
        4. Use proper stop-loss
        
        **Types of Doji:**
        - **Long-legged Doji**: Long wicks, high volatility
        - **Gravestone Doji**: Long upper wick, bearish
        - **Dragonfly Doji**: Long lower wick, bullish
        """)
    
    with col2:
        # Create sample Doji candlestick
        fig = create_sample_candlestick([
            {'open': 100, 'high': 105, 'low': 95, 'close': 100, 'label': 'Doji'}
        ], title="Doji Pattern")
        st.plotly_chart(fig, use_container_width=True)


def display_hammer_pattern():
    """Display Hammer pattern information"""
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
        ### Hammer - Bullish Reversal Signal
        
        **What it looks like:**
        - Small body at the top
        - Long lower wick (2-3x body size)
        - Little to no upper wick
        - Can be red or green
        
        **What it means:**
        - Sellers pushed price down
        - Buyers regained control
        - Strong bullish reversal signal
        
        **How to trade:**
        1. Find Hammer after downtrend
        2. Confirm with next green candle
        3. Enter long position
        4. Stop-loss below Hammer low
        5. Target previous resistance
        
        **Success factors:**
        - Appears after clear downtrend
        - Higher volume than average
        - Followed by bullish confirmation
        """)
    
    with col2:
        fig = create_sample_candlestick([
            {'open': 95, 'high': 96, 'low': 85, 'close': 94, 'label': 'Hammer'}
        ], title="Hammer Pattern")
        st.plotly_chart(fig, use_container_width=True)


def display_shooting_star_pattern():
    """Display Shooting Star pattern"""
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
        ### Shooting Star - Bearish Reversal Signal
        
        **What it looks like:**
        - Small body at the bottom
        - Long upper wick (2-3x body size)
        - Little to no lower wick
        - Opposite of Hammer
        
        **What it means:**
        - Buyers pushed price up
        - Sellers took control
        - Strong bearish reversal signal
        
        **How to trade:**
        1. Find after uptrend
        2. Wait for bearish confirmation
        3. Enter short position
        4. Stop-loss above high
        5. Target previous support
        """)
    
    with col2:
        fig = create_sample_candlestick([
            {'open': 95, 'high': 105, 'low': 94, 'close': 96, 'label': 'Shooting Star'}
        ], title="Shooting Star Pattern")
        st.plotly_chart(fig, use_container_width=True)


def display_bullish_engulfing_pattern():
    """Display Bullish Engulfing pattern"""
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
        ### Bullish Engulfing - Strong Reversal
        
        **What it looks like:**
        - Two candlesticks
        - First: Small red candle
        - Second: Large green candle that completely engulfs the first
        
        **What it means:**
        - Sellers exhausted
        - Bulls take complete control
        - Very strong reversal signal
        
        **Trading rules:**
        1. Must appear after downtrend
        2. Second candle opens below first close
        3. Second candle closes above first open
        4. Larger engulfing = stronger signal
        """)
    
    with col2:
        fig = create_sample_candlestick([
            {'open': 100, 'high': 101, 'low': 95, 'close': 96, 'label': 'Day 1'},
            {'open': 95, 'high': 105, 'low': 94, 'close': 104, 'label': 'Day 2'}
        ], title="Bullish Engulfing")
        st.plotly_chart(fig, use_container_width=True)


def display_bearish_engulfing_pattern():
    """Display Bearish Engulfing pattern"""
    st.markdown("""
    ### Bearish Engulfing - Strong Bearish Reversal
    
    **Pattern Structure:**
    - Opposite of Bullish Engulfing
    - Small green candle followed by large red candle
    - Red candle completely engulfs the green one
    
    **Significance:**
    - Buyers exhausted at resistance
    - Bears take full control
    - Strong sell signal
    
    **Trading Strategy:**
    - Wait for confirmation
    - Enter short below engulfing candle
    - Stop-loss above pattern high
    - Target support levels
    """)


def display_morning_star_pattern():
    """Display Morning Star pattern"""
    st.markdown("""
    ### Morning Star - Three-Candle Reversal
    
    **Pattern Components:**
    1. **First Candle**: Large red candle (downtrend continues)
    2. **Second Candle**: Small body (indecision), can be red or green
    3. **Third Candle**: Large green candle (reversal confirmed)
    
    **What it signals:**
    - End of downtrend
    - Bulls gaining strength
    - High probability reversal
    
    **Trading Approach:**
    - Wait for third candle to close green
    - Enter long at close of third candle
    - Stop-loss below pattern low
    - Strong signal when at support level
    """)


def display_evening_star_pattern():
    """Display Evening Star pattern"""
    st.markdown("""
    ### Evening Star - Bearish Three-Candle Pattern
    
    **Pattern Components:**
    1. **First Candle**: Large green candle (uptrend)
    2. **Second Candle**: Small indecision candle
    3. **Third Candle**: Large red candle (reversal)
    
    **Interpretation:**
    - Uptrend losing momentum
    - Bears taking control
    - Reliable reversal signal
    
    **How to Use:**
    - Identify at resistance levels
    - Wait for complete pattern formation
    - Enter short after third candle
    - Place stop-loss above pattern high
    """)


def display_three_white_soldiers_pattern():
    """Display Three White Soldiers"""
    st.markdown("""
    ### Three White Soldiers - Strong Bullish Pattern
    
    **Characteristics:**
    - Three consecutive long green candles
    - Each opens within previous candle's body
    - Each closes near its high
    - Shows strong buying pressure
    
    **When to trade:**
    - Appears after downtrend
    - Consistent progression higher
    - Rising volume confirms strength
    - Enter on third candle or pullback
    """)


def display_three_black_crows_pattern():
    """Display Three Black Crows"""
    st.markdown("""
    ### Three Black Crows - Strong Bearish Pattern
    
    **Characteristics:**
    - Three consecutive long red candles
    - Each opens within previous candle's body
    - Each closes near its low
    - Shows strong selling pressure
    
    **Trading Signal:**
    - Appears after uptrend
    - Consistent decline
    - High volume confirms weakness
    - Consider short position
    """)


def create_sample_candlestick(candles, title="Candlestick Pattern"):
    """Create a sample candlestick chart for visualization"""
    fig = go.Figure()
    
    dates = [datetime.now() + timedelta(days=i) for i in range(len(candles))]
    
    for i, candle in enumerate(candles):
        color = 'green' if candle['close'] >= candle['open'] else 'red'
        
        # Body
        fig.add_trace(go.Box(
            x=[dates[i]],
            q1=[min(candle['open'], candle['close'])],
            median=[candle['open']],
            q3=[max(candle['open'], candle['close'])],
            lowerfence=[candle['low']],
            upperfence=[candle['high']],
            marker_color=color,
            fillcolor=color,
            line_color=color,
            showlegend=False,
            name=candle.get('label', '')
        ))
    
    fig.update_layout(
        title=title,
        yaxis_title="Price",
        height=300,
        showlegend=False,
        template='plotly_white'
    )
    
    return fig


def display_indicator_guide():
    """Display technical indicators guide"""
    st.subheader("📊 Technical Indicators Explained")
    
    indicator = st.selectbox(
        "Select an indicator:",
        ["RSI", "MACD", "Moving Averages", "Bollinger Bands", "Volume Analysis"]
    )
    
    if indicator == "RSI":
        display_rsi_guide()
    elif indicator == "MACD":
        display_macd_guide()
    elif indicator == "Moving Averages":
        display_ma_guide()
    elif indicator == "Bollinger Bands":
        display_bb_guide()
    elif indicator == "Volume Analysis":
        display_volume_guide()


def display_rsi_guide():
    """Display RSI indicator guide"""
    st.markdown("""
    ### RSI (Relative Strength Index)
    
    **What is RSI?**
    - Momentum oscillator measuring speed and change of price movements
    - Values range from 0 to 100
    - Developed by J. Welles Wilder
    
    **Key Levels:**
    - **Above 70**: Overbought - potential sell signal
    - **Below 30**: Oversold - potential buy signal
    - **50**: Neutral - trend strength indicator
    
    **How to Use RSI:**
    
    1. **Overbought/Oversold Strategy:**
       - Buy when RSI crosses above 30 from below
       - Sell when RSI crosses below 70 from above
       - Wait for confirmation
    
    2. **Divergence Trading:**
       - **Bullish Divergence**: Price makes lower low, RSI makes higher low
       - **Bearish Divergence**: Price makes higher high, RSI makes lower high
       - Strong reversal signals
    
    3. **Trend Confirmation:**
       - In uptrend: RSI stays above 40-50
       - In downtrend: RSI stays below 50-60
       - Use for trend strength assessment
    
    **Pro Tips:**
    - RSI can stay overbought/oversold in strong trends
    - Combine with price action for better signals
    - Adjust periods (default 14) based on timeframe
    - Works best in ranging markets
    """)
    
    # Show example RSI chart
    st.markdown("---")
    st.markdown("#### Example: RSI Signals")
    
    # Create sample data
    dates = pd.date_range(start='2024-01-01', periods=100, freq='D')
    prices = 100 + np.cumsum(np.random.randn(100) * 2)
    rsi = 50 + 20 * np.sin(np.linspace(0, 4 * np.pi, 100))
    
    fig = go.Figure()
    
    # Price subplot
    fig.add_trace(go.Scatter(x=dates, y=prices, name='Price', line=dict(color='blue')))
    
    # Create second y-axis for RSI
    fig2 = go.Figure()
    fig2.add_trace(go.Scatter(x=dates, y=rsi, name='RSI', line=dict(color='purple')))
    fig2.add_hline(y=70, line_dash="dash", line_color="red", annotation_text="Overbought (70)")
    fig2.add_hline(y=30, line_dash="dash", line_color="green", annotation_text="Oversold (30)")
    fig2.add_hline(y=50, line_dash="dot", line_color="gray")
    
    fig2.update_layout(
        title="RSI Example Chart",
        yaxis_title="RSI Value",
        xaxis_title="Date",
        height=300,
        template='plotly_white'
    )
    
    st.plotly_chart(fig2, use_container_width=True)


def display_macd_guide():
    """Display MACD indicator guide"""
    st.markdown("""
    ### MACD (Moving Average Convergence Divergence)
    
    **Components:**
    1. **MACD Line**: 12-period EMA - 26-period EMA
    2. **Signal Line**: 9-period EMA of MACD Line
    3. **Histogram**: MACD Line - Signal Line
    
    **Trading Signals:**
    
    1. **Crossover Signals:**
       - **Bullish**: MACD crosses above Signal Line (buy)
       - **Bearish**: MACD crosses below Signal Line (sell)
    
    2. **Zero Line Crossover:**
       - Above zero: Bullish momentum
       - Below zero: Bearish momentum
    
    3. **Divergence:**
       - Price and MACD move in opposite directions
       - Strong reversal indicator
    
    **Best Practices:**
    - Works well in trending markets
    - Combine with price support/resistance
    - Histogram shows momentum strength
    - Use on higher timeframes for reliability
    """)


def display_ma_guide():
    """Display Moving Averages guide"""
    st.markdown("""
    ### Moving Averages (MA)
    
    **Types of Moving Averages:**
    
    1. **Simple Moving Average (SMA)**
       - Average of closing prices over period
       - All prices weighted equally
       - Smooth but lags current price
    
    2. **Exponential Moving Average (EMA)**
       - Gives more weight to recent prices
       - Responds faster to price changes
       - Preferred by day traders
    
    **Common Periods:**
    - **20-day**: Short-term trend
    - **50-day**: Medium-term trend
    - **200-day**: Long-term trend
    
    **Trading Strategies:**
    
    1. **Golden Cross (Bullish)**
       - Short MA crosses above long MA
       - Example: 50-day crosses above 200-day
       - Strong buy signal
    
    2. **Death Cross (Bearish)**
       - Short MA crosses below long MA
       - Example: 50-day crosses below 200-day
       - Strong sell signal
    
    3. **Dynamic Support/Resistance**
       - MA acts as support in uptrend
       - MA acts as resistance in downtrend
       - Bounce/rejection points for entries
    
    4. **Price-MA Relationship**
       - Price above MA: Bullish
       - Price below MA: Bearish
       - Distance indicates strength
    
    **Pro Tips:**
    - Multiple MAs show trend strength
    - Steeper slope = stronger trend
    - Flat MA = consolidation/ranging
    - Use with volume for confirmation
    """)


def display_bb_guide():
    """Display Bollinger Bands guide"""
    st.markdown("""
    ### Bollinger Bands
    
    **Structure:**
    - **Middle Band**: 20-period SMA
    - **Upper Band**: Middle + (2 × Standard Deviation)
    - **Lower Band**: Middle - (2 × Standard Deviation)
    
    **What They Show:**
    - Market volatility
    - Potential overbought/oversold
    - Price channels
    
    **Trading Strategies:**
    
    1. **Bollinger Bounce:**
       - Price bounces off lower band (buy)
       - Price bounces off upper band (sell)
       - Works in ranging markets
    
    2. **Bollinger Squeeze:**
       - Bands narrow (low volatility)
       - Precedes big price move
       - Breakout trading opportunity
    
    3. **Band Breakout:**
       - Price closes outside bands
       - Strong momentum signal
       - Trend continuation likely
    
    **Important Notes:**
    - 95% of price action occurs within bands
    - Wider bands = higher volatility
    - Narrower bands = lower volatility
    - Don't use as standalone indicator
    """)


def display_volume_guide():
    """Display Volume Analysis guide"""
    st.markdown("""
    ### Volume Analysis
    
    **Why Volume Matters:**
    - Confirms price movements
    - Shows conviction behind moves
    - Validates breakouts/reversals
    - "Volume precedes price"
    
    **Volume Patterns:**
    
    1. **Increasing Volume:**
       - With uptrend: Healthy, strong buying
       - With downtrend: Healthy, strong selling
       - Confirms trend validity
    
    2. **Decreasing Volume:**
       - In trend: Losing steam, potential reversal
       - In consolidation: Normal behavior
       - Low conviction moves
    
    3. **Volume Spikes:**
       - At support/resistance: Potential reversal
       - During breakout: Confirms move
       - Indicates major market event
    
    **Volume-Price Relationships:**
    
    | Price | Volume | Interpretation |
    |-------|--------|----------------|
    | ↑ | ↑ | Strong bullish (best) |
    | ↑ | ↓ | Weak rally (caution) |
    | ↓ | ↑ | Strong bearish (worst) |
    | ↓ | ↓ | Weak decline (may reverse) |
    
    **Trading Tips:**
    - Always check volume on breakouts
    - High volume = market agreement
    - Low volume = questionable move
    - Compare to average volume
    - Use volume with price action
    """)


def display_trading_strategies():
    """Display trading strategies"""
    st.subheader("📈 Common Trading Strategies")
    
    strategy = st.selectbox(
        "Select a strategy:",
        [
            "Trend Following",
            "Swing Trading",
            "Breakout Trading",
            "Support & Resistance",
            "Risk Management"
        ]
    )
    
    if strategy == "Trend Following":
        st.markdown("""
        ### Trend Following Strategy
        
        **Principle:** "The trend is your friend"
        
        **How to Identify Trends:**
        - Use moving averages (50-day, 200-day)
        - Higher highs & higher lows = Uptrend
        - Lower highs & lower lows = Downtrend
        
        **Entry Signals:**
        1. Price pullback to MA in uptrend
        2. MA crossover (Golden Cross)
        3. Breakout above resistance
        
        **Exit Signals:**
        1. Trend reversal (Death Cross)
        2. Break below key support
        3. RSI divergence
        
        **Risk Management:**
        - Stop-loss below recent swing low
        - Trail stop as trend progresses
        - Take partial profits at resistance
        """)
    
    elif strategy == "Swing Trading":
        st.markdown("""
        ### Swing Trading Strategy
        
        **Timeframe:** Hold 2-10 days
        
        **Setup:**
        1. Identify strong trend
        2. Wait for pullback
        3. Enter when momentum returns
        
        **Entry Points:**
        - Fibonacci retracement levels (38.2%, 50%, 61.8%)
        - Previous support becomes resistance (or vice versa)
        - Moving average support
        
        **Exit Strategy:**
        - Target previous high/low
        - Use 2:1 or 3:1 risk-reward ratio
        - Trailing stop for trend continuation
        
        **Best Indicators:**
        - RSI (30/70 levels)
        - MACD crossovers
        - Volume confirmation
        """)
    
    elif strategy == "Breakout Trading":
        st.markdown("""
        ### Breakout Trading Strategy
        
        **What is a Breakout?**
        Price moves beyond defined support or resistance level
        
        **Types of Breakouts:**
        1. **Range Breakout**: Out of consolidation
        2. **Triangle Breakout**: From chart pattern
        3. **Resistance Breakout**: Above key level
        
        **How to Trade Breakouts:**
        
        **Entry:**
        - Wait for close beyond level
        - Look for volume spike (2x average minimum)
        - Confirm with momentum indicator
        
        **Confirmation:**
        - Strong volume
        - Quick, decisive move
        - Minimal retracement
        
        **Risk Management:**
        - Stop-loss just inside breakout level
        - Target: Range height added to breakout point
        - Watch for false breakouts
        
        **False Breakout Signs:**
        - Low volume
        - Quick reversal
        - Multiple failed attempts
        """)
    
    elif strategy == "Support & Resistance":
        st.markdown("""
        ### Support & Resistance Trading
        
        **Definitions:**
        - **Support**: Price level where buying interest emerges
        - **Resistance**: Price level where selling pressure appears
        
        **How to Find S&R:**
        1. Previous highs and lows
        2. Psychological levels (round numbers)
        3. Moving averages
        4. Fibonacci levels
        5. Trend lines
        
        **Trading at Support:**
        - Look for bounce signals (Hammer, Bullish Engulfing)
        - Entry near support with volume
        - Stop-loss below support
        - Target resistance level
        
        **Trading at Resistance:**
        - Look for rejection signals (Shooting Star, Bearish Engulfing)
        - Entry near resistance
        - Stop-loss above resistance
        - Target support level
        
        **Role Reversal:**
        - Broken resistance becomes support
        - Broken support becomes resistance
        - Retest offers entry opportunity
        """)
    
    else:  # Risk Management
        st.markdown("""
        ### Risk Management Principles
        
        **The Most Important Skill in Trading**
        
        **Position Sizing Rules:**
        - Never risk more than 1-2% per trade
        - Smaller positions in uncertain conditions
        - Calculate: (Account Size × Risk %) ÷ (Entry - Stop Loss)
        
        **Stop-Loss Strategies:**
        1. **Fixed Percentage**: 2% below entry
        2. **Technical**: Below support/above resistance
        3. **ATR-Based**: 1.5-2× Average True Range
        4. **Time-Based**: Exit if no move in X days
        
        **Take-Profit Levels:**
        - Minimum 2:1 reward-risk ratio
        - Scale out at resistance levels
        - Trail stops in trending markets
        - Fibonacci extensions (161.8%, 261.8%)
        
        **Portfolio Management:**
        - Diversify across sectors
        - Don't over-leverage
        - Keep cash reserves (20-30%)
        - Review and rebalance monthly
        
        **Emotional Control:**
        - Follow your trading plan
        - Don't revenge trade after losses
        - Accept that losses are part of trading
        - Keep a trading journal
        - Take breaks after big wins/losses
        
        **Golden Rules:**
        1. Cut losses short
        2. Let winners run
        3. Never average down losing trades
        4. Use proper position sizing
        5. Have an exit plan before entry
        """)


def display_analysis_workflow():
    """Display step-by-step analysis guide"""
    st.subheader("🎯 Step-by-Step Stock Analysis")
    
    st.markdown("""
    ## Complete Analysis Workflow
    
    Follow this systematic approach to analyze any stock:
    """)
    
    with st.expander("📊 STEP 1: Market Context", expanded=True):
        st.markdown("""
        **Check Overall Market Conditions:**
        - What's the general market trend? (Bull/Bear/Neutral)
        - Check major indices (S&P 500, NASDAQ)
        - Look at sector performance
        - Review recent economic news
        
        **Why it matters:** Stocks often follow market direction. Trading against the market is harder.
        """)
    
    with st.expander("📈 STEP 2: Identify the Trend"):
        st.markdown("""
        **Use Multiple Timeframes:**
        1. Monthly/Weekly: Long-term trend
        2. Daily: Medium-term trend
        3. 4H/1H: Short-term trend
        
        **Tools to Use:**
        - Moving averages (20, 50, 200-day)
        - Trend lines
        - Higher highs/lows (uptrend)
        - Lower highs/lows (downtrend)
        
        **Action:** Trade in direction of dominant trend
        """)
    
    with st.expander("💪 STEP 3: Confirm Momentum"):
        st.markdown("""
        **Check Momentum Indicators:**
        - **RSI**: Is it overbought (>70) or oversold (<30)?
        - **MACD**: Are we seeing bullish or bearish crossover?
        - **Volume**: Is volume increasing with price moves?
        
        **What to look for:**
        - Strong momentum = Trend continuation likely
        - Weak momentum = Potential reversal
        - Divergence = Warning sign
        """)
    
    with st.expander("🎯 STEP 4: Find Entry Points"):
        st.markdown("""
        **Look for Entry Triggers:**
        1. **Support/Resistance:** Buy at support, sell at resistance
        2. **Candlestick Patterns:** Hammer, Engulfing, Morning Star
        3. **MA Pullbacks:** Price touches MA in trending market
        4. **Breakouts:** Clear break with volume
        
        **Confirmation Checklist:**
        - ✓ Volume spike
        - ✓ Momentum aligned
        - ✓ Candlestick pattern
        - ✓ At key technical level
        """)
    
    with st.expander("🛡️ STEP 5: Plan Your Exit"):
        st.markdown("""
        **Before You Enter, Know Your Exits:**
        
        **Stop-Loss Placement:**
        - Below support for long positions
        - Above resistance for short positions
        - Maximum 2% account risk
        
        **Take-Profit Targets:**
        - Previous high/low
        - Next resistance/support
        - 2:1 or 3:1 risk-reward minimum
        
        **Exit Rules:**
        - Stick to your stops
        - Don't move stops against you
        - Trail stops in strong trends
        - Take partial profits at targets
        """)
    
    with st.expander("📝 STEP 6: Review and Learn"):
        st.markdown("""
        **Keep a Trading Journal:**
        - Screenshot entry point
        - Note your analysis
        - Record entry/exit prices
        - Document what worked/didn't
        
        **Weekly Review:**
        - Win rate percentage
        - Average risk-reward
        - Common mistakes
        - Patterns in winners/losers
        
        **Continuous Improvement:**
        - Learn from losses (they're tuition)
        - Identify your edge
        - Refine your strategy
        - Stay disciplined
        """)
    
    st.markdown("---")
    st.success("""
    **Remember:** Good analysis doesn't guarantee profits, but it dramatically improves your odds.
    Be patient, disciplined, and always manage your risk!
    """)
