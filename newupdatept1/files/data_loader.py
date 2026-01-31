"""
Data Loader Module
Loads stock data from clean_OHLC folder
"""

import os
import pandas as pd
import streamlit as st


class StockDataLoader:
    """Load and manage stock data from CSV files"""
    
    def __init__(self, data_dir="clean_OHLC"):
        self.data_dir = data_dir
    
    def get_available_stocks(self):
        """Get list of available stock symbols"""
        if not os.path.exists(self.data_dir):
            return []
        
        stocks = []
        for file in os.listdir(self.data_dir):
            if file.endswith('.csv'):
                symbol = file.replace('.csv', '')
                stocks.append(symbol)
        
        return sorted(stocks)
    
    @st.cache_data(ttl=3600)
    def load_stock_data(_self, symbol, days=None):
        """
        Load stock data from CSV
        
        Args:
            symbol: Stock symbol (e.g., 'NABIL')
            days: Number of days to load (None = all data)
        
        Returns:
            pd.DataFrame with OHLCV data
        """
        file_path = os.path.join(_self.data_dir, f"{symbol}.csv")
        
        if not os.path.exists(file_path):
            st.error(f"Data file not found: {file_path}")
            return None
        
        try:
            # Load CSV
            df = pd.read_csv(file_path)
            
            # Check for Date column
            if 'Date' not in df.columns:
                st.error(f"CSV must have 'Date' column")
                return None
            
            # Parse date
            df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
            df = df.dropna(subset=['Date'])
            
            # Set index
            df.set_index('Date', inplace=True)
            
            # Sort by date
            df.sort_index(inplace=True)
            
            # Ensure required columns exist
            required = ['Open', 'High', 'Low', 'Close', 'Volume']
            missing = [col for col in required if col not in df.columns]
            
            if missing:
                st.error(f"Missing columns: {missing}")
                return None
            
            # Keep only OHLCV (+ optional Turnover)
            keep_cols = ['Open', 'High', 'Low', 'Close', 'Volume']
            if 'Turnover' in df.columns:
                keep_cols.append('Turnover')
            
            df = df[keep_cols]
            
            # Filter by days if specified
            if days:
                df = df.tail(days)
            
            # Remove any NaN values
            df = df.dropna()
            
            return df
            
        except Exception as e:
            st.error(f"Error loading data: {str(e)}")
            return None
    
    def get_latest_price(self, symbol):
        """Get latest closing price"""
        df = self.load_stock_data(symbol)
        
        if df is not None and not df.empty:
            return df['Close'].iloc[-1]
        
        return None
    
    def validate_data(self, df):
        """Validate data integrity"""
        if df is None or df.empty:
            return False, "DataFrame is empty"
        
        required = ['Open', 'High', 'Low', 'Close', 'Volume']
        missing = [col for col in required if col not in df.columns]
        
        if missing:
            return False, f"Missing columns: {missing}"
        
        # Check for NaN
        if df[required].isnull().any().any():
            return False, "Data contains NaN values"
        
        # Check for negative prices
        if (df[['Open', 'High', 'Low', 'Close']] < 0).any().any():
            return False, "Data contains negative prices"
        
        return True, "Data is valid"
