"""
Utility Functions Module
Helper functions for various tasks throughout the application.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import streamlit as st


def format_currency(value: float, currency: str = "USD") -> str:
    """
    Format a number as currency.
    
    Args:
        value: Numeric value
        currency: Currency code
    
    Returns:
        str: Formatted currency string
    """
    if currency == "USD":
        return f"${value:,.2f}"
    else:
        return f"{value:,.2f} {currency}"


def format_percentage(value: float, include_sign: bool = True) -> str:
    """
    Format a number as percentage.
    
    Args:
        value: Numeric value (0.05 = 5%)
        include_sign: Include +/- sign
    
    Returns:
        str: Formatted percentage string
    """
    sign = "+" if value >= 0 and include_sign else ""
    return f"{sign}{value:.2f}%"


def calculate_percentage_change(old_value: float, new_value: float) -> float:
    """
    Calculate percentage change between two values.
    
    Args:
        old_value: Original value
        new_value: New value
    
    Returns:
        float: Percentage change
    """
    if old_value == 0:
        return 0.0
    
    return ((new_value - old_value) / old_value) * 100


def add_business_days(start_date: datetime, num_days: int) -> datetime:
    """
    Add business days to a date (skipping weekends).
    
    Args:
        start_date: Starting date
        num_days: Number of business days to add
    
    Returns:
        datetime: Resulting date
    """
    current_date = start_date
    days_added = 0
    
    while days_added < num_days:
        current_date += timedelta(days=1)
        # Skip weekends (5=Saturday, 6=Sunday)
        if current_date.weekday() < 5:
            days_added += 1
    
    return current_date


def validate_dataframe(df: pd.DataFrame, required_columns: list) -> bool:
    """
    Validate if a DataFrame has required columns.
    
    Args:
        df: DataFrame to validate
        required_columns: List of required column names
    
    Returns:
        bool: True if valid, False otherwise
    """
    if df is None or df.empty:
        return False
    
    for col in required_columns:
        if col not in df.columns:
            return False
    
    return True


def get_date_range_string(df: pd.DataFrame) -> str:
    """
    Get a string representation of the date range in a DataFrame.
    
    Args:
        df: DataFrame with DatetimeIndex
    
    Returns:
        str: Date range string
    """
    if df is None or df.empty:
        return "No data"
    
    start_date = df.index[0].strftime('%Y-%m-%d')
    end_date = df.index[-1].strftime('%Y-%m-%d')
    
    return f"{start_date} to {end_date}"


def calculate_sharpe_ratio(returns: pd.Series, risk_free_rate: float = 0.02) -> float:
    """
    Calculate Sharpe ratio for a series of returns.
    
    Args:
        returns: Series of returns
        risk_free_rate: Annual risk-free rate
    
    Returns:
        float: Sharpe ratio
    """
    if returns.empty or returns.std() == 0:
        return 0.0
    
    excess_returns = returns.mean() - (risk_free_rate / 252)  # Daily risk-free rate
    return (excess_returns / returns.std()) * np.sqrt(252)  # Annualized


def calculate_max_drawdown(prices: pd.Series) -> float:
    """
    Calculate maximum drawdown from peak.
    
    Args:
        prices: Series of prices
    
    Returns:
        float: Maximum drawdown percentage
    """
    if prices.empty:
        return 0.0
    
    cumulative = (1 + prices.pct_change()).cumprod()
    running_max = cumulative.cummax()
    drawdown = (cumulative - running_max) / running_max
    
    return drawdown.min() * 100


def smooth_series(series: pd.Series, window: int = 5) -> pd.Series:
    """
    Smooth a time series using moving average.
    
    Args:
        series: Time series to smooth
        window: Window size for moving average
    
    Returns:
        pd.Series: Smoothed series
    """
    return series.rolling(window=window, center=True).mean()


def detect_outliers(series: pd.Series, threshold: float = 3.0) -> pd.Series:
    """
    Detect outliers using z-score method.
    
    Args:
        series: Series to check for outliers
        threshold: Z-score threshold
    
    Returns:
        pd.Series: Boolean series indicating outliers
    """
    z_scores = np.abs((series - series.mean()) / series.std())
    return z_scores > threshold


def create_summary_stats(df: pd.DataFrame) -> dict:
    """
    Create summary statistics for stock data.
    
    Args:
        df: DataFrame with stock data
    
    Returns:
        dict: Summary statistics
    """
    if df.empty or 'Close' not in df.columns:
        return {}
    
    returns = df['Close'].pct_change().dropna()
    
    stats = {
        'mean_price': df['Close'].mean(),
        'median_price': df['Close'].median(),
        'std_price': df['Close'].std(),
        'min_price': df['Close'].min(),
        'max_price': df['Close'].max(),
        'mean_return': returns.mean(),
        'std_return': returns.std(),
        'positive_days': (returns > 0).sum(),
        'negative_days': (returns < 0).sum(),
        'total_days': len(df)
    }
    
    return stats


def export_to_csv(df: pd.DataFrame, filename: str):
    """
    Export DataFrame to CSV file.
    
    Args:
        df: DataFrame to export
        filename: Output filename
    """
    try:
        df.to_csv(filename)
        st.success(f"Data exported to {filename}")
    except Exception as e:
        st.error(f"Error exporting data: {str(e)}")


def load_config(config_path: str = "config.json") -> dict:
    """
    Load configuration from JSON file.
    
    Args:
        config_path: Path to config file
    
    Returns:
        dict: Configuration dictionary
    """
    import json
    
    try:
        with open(config_path, 'r') as f:
            config = json.load(f)
        return config
    except FileNotFoundError:
        # Return default config if file doesn't exist
        return {
            'default_period': '2y',
            'default_model': 'LSTM (Deep Learning)',
            'sequence_length': 60,
            'prediction_days': 30
        }


def create_error_message(error: Exception, context: str = "") -> str:
    """
    Create a user-friendly error message.
    
    Args:
        error: Exception object
        context: Additional context about the error
    
    Returns:
        str: Formatted error message
    """
    error_type = type(error).__name__
    error_msg = str(error)
    
    if context:
        return f"Error in {context}: {error_type} - {error_msg}"
    else:
        return f"{error_type}: {error_msg}"


def log_analysis(ticker: str, prediction: float, timestamp: datetime = None):
    """
    Log analysis results for tracking (optional feature).
    
    Args:
        ticker: Stock ticker
        prediction: Predicted price
        timestamp: Timestamp of analysis
    """
    if timestamp is None:
        timestamp = datetime.now()
    
    log_entry = {
        'ticker': ticker,
        'prediction': prediction,
        'timestamp': timestamp.strftime('%Y-%m-%d %H:%M:%S')
    }
    
    # In a production app, this would save to a database or log file
    # For now, just return the log entry
    return log_entry
