"""
Data Preprocessing Module
Handles data cleaning, normalization, and feature engineering.
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler
import streamlit as st


def preprocess_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean and preprocess stock data.
    
    Args:
        df (pd.DataFrame): Raw stock data
    
    Returns:
        pd.DataFrame: Cleaned and preprocessed data
    """
    # Create a copy to avoid modifying original
    df_clean = df.copy()
    
    # Remove any rows with missing values
    df_clean = df_clean.dropna()
    
    # Ensure we have the required columns
    required_columns = ['Open', 'High', 'Low', 'Close', 'Volume']
    for col in required_columns:
        if col not in df_clean.columns:
            raise ValueError(f"Missing required column: {col}")
    
    # Remove any duplicate dates
    df_clean = df_clean[~df_clean.index.duplicated(keep='first')]
    
    # Sort by date
    df_clean = df_clean.sort_index()
    
    # Calculate daily returns
    df_clean['Returns'] = df_clean['Close'].pct_change()
    
    # Calculate price range
    df_clean['Price_Range'] = df_clean['High'] - df_clean['Low']
    
    # Calculate average price
    df_clean['Avg_Price'] = (df_clean['High'] + df_clean['Low']) / 2
    
    # Remove the first row (NaN from pct_change)
    df_clean = df_clean.dropna()
    
    return df_clean


def calculate_technical_indicators(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate technical indicators for stock analysis.
    
    Args:
        df (pd.DataFrame): Preprocessed stock data
    
    Returns:
        pd.DataFrame: Data with technical indicators added
    """
    df_indicators = df.copy()
    
    # Simple Moving Averages (SMA)
    df_indicators['SMA_10'] = df_indicators['Close'].rolling(window=10).mean()
    df_indicators['SMA_20'] = df_indicators['Close'].rolling(window=20).mean()
    df_indicators['SMA_50'] = df_indicators['Close'].rolling(window=50).mean()
    
    # Exponential Moving Averages (EMA)
    df_indicators['EMA_10'] = df_indicators['Close'].ewm(span=10, adjust=False).mean()
    df_indicators['EMA_20'] = df_indicators['Close'].ewm(span=20, adjust=False).mean()
    df_indicators['EMA_50'] = df_indicators['Close'].ewm(span=50, adjust=False).mean()
    
    # Relative Strength Index (RSI)
    df_indicators['RSI'] = calculate_rsi(df_indicators['Close'], window=14)
    
    # Moving Average Convergence Divergence (MACD)
    df_indicators['MACD'], df_indicators['MACD_Signal'] = calculate_macd(df_indicators['Close'])
    
    # Bollinger Bands
    df_indicators['BB_Upper'], df_indicators['BB_Middle'], df_indicators['BB_Lower'] = calculate_bollinger_bands(
        df_indicators['Close'], window=20
    )
    
    # Volume Moving Average
    df_indicators['Volume_MA'] = df_indicators['Volume'].rolling(window=20).mean()
    
    # Price momentum
    df_indicators['Momentum'] = df_indicators['Close'] - df_indicators['Close'].shift(10)
    
    # Volatility (standard deviation of returns)
    df_indicators['Volatility'] = df_indicators['Returns'].rolling(window=20).std()
    
    # Drop rows with NaN values from indicator calculations
    df_indicators = df_indicators.dropna()
    
    return df_indicators


def calculate_rsi(prices: pd.Series, window: int = 14) -> pd.Series:
    """
    Calculate Relative Strength Index (RSI).
    
    Args:
        prices (pd.Series): Price series
        window (int): RSI calculation window
    
    Returns:
        pd.Series: RSI values
    """
    # Calculate price changes
    delta = prices.diff()
    
    # Separate gains and losses
    gain = (delta.where(delta > 0, 0)).rolling(window=window).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=window).mean()
    
    # Calculate RS and RSI
    rs = gain / loss
    rsi = 100 - (100 / (1 + rs))
    
    return rsi


def calculate_macd(prices: pd.Series, fast: int = 12, slow: int = 26, signal: int = 9) -> tuple:
    """
    Calculate MACD (Moving Average Convergence Divergence).
    
    Args:
        prices (pd.Series): Price series
        fast (int): Fast EMA period
        slow (int): Slow EMA period
        signal (int): Signal line period
    
    Returns:
        tuple: (MACD line, Signal line)
    """
    # Calculate EMAs
    ema_fast = prices.ewm(span=fast, adjust=False).mean()
    ema_slow = prices.ewm(span=slow, adjust=False).mean()
    
    # Calculate MACD line
    macd_line = ema_fast - ema_slow
    
    # Calculate signal line
    signal_line = macd_line.ewm(span=signal, adjust=False).mean()
    
    return macd_line, signal_line


def calculate_bollinger_bands(prices: pd.Series, window: int = 20, num_std: float = 2) -> tuple:
    """
    Calculate Bollinger Bands.
    
    Args:
        prices (pd.Series): Price series
        window (int): Moving average window
        num_std (float): Number of standard deviations
    
    Returns:
        tuple: (Upper band, Middle band, Lower band)
    """
    # Calculate middle band (SMA)
    middle_band = prices.rolling(window=window).mean()
    
    # Calculate standard deviation
    std = prices.rolling(window=window).std()
    
    # Calculate upper and lower bands
    upper_band = middle_band + (std * num_std)
    lower_band = middle_band - (std * num_std)
    
    return upper_band, middle_band, lower_band


def create_sequences(data: np.ndarray, sequence_length: int = 60) -> tuple:
    """
    Create sequences for time series prediction (LSTM input format).
    
    Args:
        data (np.ndarray): Scaled data array
        sequence_length (int): Length of each sequence
    
    Returns:
        tuple: (X sequences, y targets)
    """
    X, y = [], []
    
    for i in range(sequence_length, len(data)):
        X.append(data[i-sequence_length:i])
        y.append(data[i, 0])  # Assuming Close price is first column
    
    return np.array(X), np.array(y)


def prepare_data_for_model(df: pd.DataFrame, feature_columns: list = None, sequence_length: int = 60) -> dict:
    """
    Prepare data for model training/prediction.
    
    Args:
        df (pd.DataFrame): DataFrame with features
        feature_columns (list): Columns to use as features (None = use all numeric)
        sequence_length (int): Sequence length for LSTM
    
    Returns:
        dict: Dictionary containing scaled data, scaler, and sequences
    """
    # If no feature columns specified, use all numeric columns
    if feature_columns is None:
        feature_columns = df.select_dtypes(include=[np.number]).columns.tolist()
    
    # Extract features
    data = df[feature_columns].values
    
    # Scale the data
    scaler = MinMaxScaler(feature_range=(0, 1))
    scaled_data = scaler.fit_transform(data)
    
    # Create sequences for time series models
    X, y = create_sequences(scaled_data, sequence_length)
    
    return {
        'X': X,
        'y': y,
        'scaled_data': scaled_data,
        'scaler': scaler,
        'feature_columns': feature_columns,
        'raw_data': data
    }


def inverse_transform_predictions(predictions: np.ndarray, scaler: MinMaxScaler, feature_count: int) -> np.ndarray:
    """
    Inverse transform predictions back to original scale.
    
    Args:
        predictions (np.ndarray): Scaled predictions
        scaler (MinMaxScaler): Fitted scaler object
        feature_count (int): Number of features used in scaling
    
    Returns:
        np.ndarray: Predictions in original scale
    """
    # Reshape predictions to match scaler's expected input
    predictions_reshaped = predictions.reshape(-1, 1)
    
    # Create dummy array with same shape as original features
    dummy = np.zeros((predictions_reshaped.shape[0], feature_count))
    dummy[:, 0] = predictions_reshaped[:, 0]
    
    # Inverse transform
    predictions_original = scaler.inverse_transform(dummy)[:, 0]
    
    return predictions_original
