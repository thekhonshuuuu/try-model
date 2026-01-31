"""
Data Loader Module (LOCAL CSV VERSION)
Replaces yfinance and loads data from clean_ohlc folder.
"""

import os
import pandas as pd
import streamlit as st
from datetime import timedelta

# Folder containing cleaned OHLC CSVs
CLEAN_OHLC_DIR = "clean_ohlc"


# --------------------------------------------------
# LOAD STOCK DATA (REPLACES yf.download)
# --------------------------------------------------
@st.cache_data(ttl=3600)
def load_stock_data(symbol: str, period: str = "2y") -> pd.DataFrame:
    """
    Load historical stock data from local clean_ohlc CSVs.

    Args:
        symbol (str): Stock symbol (e.g., 'NABIL')
        period (str): '1y', '2y', '5y', 'max'

    Returns:
        pd.DataFrame or None
    """
    try:
        file_path = os.path.join(CLEAN_OHLC_DIR, f"{symbol}.csv")

        if not os.path.exists(file_path):
            st.error(f"No local data found for {symbol}")
            return None

        df = pd.read_csv(file_path)

        # Ensure Date exists
        if 'Date' not in df.columns:
            st.error(f"{symbol}.csv has no Date column")
            return None

        # Convert Date
        df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
        df = df.dropna(subset=['Date'])

        # Sort and index
        df = df.sort_values('Date')
        df.set_index('Date', inplace=True)

        # Keep only OHLCV (yfinance-compatible)
        df = df[['Open', 'High', 'Low', 'Close', 'Volume']]

        # ---- PERIOD HANDLING ----
        if period != "max":
            years = int(period.replace("y", ""))
            cutoff = df.index.max() - timedelta(days=years * 365)
            df = df.loc[df.index >= cutoff]

        if df.empty:
            return None

        return df

    except Exception as e:
        st.error(f"Error loading data for {symbol}: {e}")
        return None


# --------------------------------------------------
# VALIDATE SYMBOL
# --------------------------------------------------
def validate_ticker(symbol: str) -> bool:
    """
    Check if symbol exists in clean_ohlc folder.
    """
    file_path = os.path.join(CLEAN_OHLC_DIR, f"{symbol}.csv")
    return os.path.exists(file_path)


# --------------------------------------------------
# LOAD FROM CSV (GENERIC)
# --------------------------------------------------
def load_from_csv(filepath: str) -> pd.DataFrame:
    """
    Load OHLC data from any CSV file.
    """
    try:
        df = pd.read_csv(filepath)

        if 'Date' in df.columns:
            df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
            df = df.dropna(subset=['Date'])
            df.set_index('Date', inplace=True)

        df = df.sort_index()
        return df

    except Exception as e:
        st.error(f"Error loading CSV: {e}")
        return None


# --------------------------------------------------
# STOCK INFO (LOCAL VERSION)
# --------------------------------------------------
def get_stock_info(symbol: str) -> dict:
    """
    Local placeholder (NEPSE does not provide fundamentals here)
    """
    return {
        'name': symbol,
        'sector': 'N/A',
        'industry': 'N/A',
        'market_cap': 'N/A',
        'currency': 'NPR'
    }


# --------------------------------------------------
# LATEST PRICE
# --------------------------------------------------
def get_latest_price(symbol: str) -> float:
    """
    Get latest close price from local data.
    """
    df = load_stock_data(symbol, period="max")

    if df is not None and not df.empty:
        return float(df['Close'].iloc[-1])

    return None
