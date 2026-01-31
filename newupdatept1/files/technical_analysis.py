"""
Technical Analysis Module
Calculate technical indicators for stock analysis
"""

import pandas as pd
import numpy as np


class TechnicalAnalyzer:
    """Calculate technical indicators"""
    
    def __init__(self, df):
        self.df = df.copy()
    
    def calculate_all_indicators(self):
        """Calculate all technical indicators"""
        self.df = self.calculate_returns()
        self.df = self.calculate_moving_averages()
        self.df = self.calculate_rsi()
        self.df = self.calculate_macd()
        self.df = self.calculate_bollinger_bands()
        self.df = self.calculate_volatility()
        
        # Drop NaN rows from calculations
        self.df = self.df.dropna()
        
        return self.df
    
    def calculate_returns(self):
        """Calculate daily returns"""
        self.df['Returns'] = self.df['Close'].pct_change() * 100
        return self.df
    
    def calculate_moving_averages(self):
        """Calculate moving averages"""
        # Simple Moving Averages
        self.df['SMA_10'] = self.df['Close'].rolling(window=10).mean()
        self.df['SMA_20'] = self.df['Close'].rolling(window=20).mean()
        self.df['SMA_50'] = self.df['Close'].rolling(window=50).mean()
        
        # Exponential Moving Averages
        self.df['EMA_10'] = self.df['Close'].ewm(span=10, adjust=False).mean()
        self.df['EMA_20'] = self.df['Close'].ewm(span=20, adjust=False).mean()
        
        return self.df
    
    def calculate_rsi(self, period=14):
        """Calculate Relative Strength Index"""
        delta = self.df['Close'].diff()
        
        gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
        
        rs = gain / loss
        self.df['RSI'] = 100 - (100 / (1 + rs))
        
        return self.df
    
    def calculate_macd(self, fast=12, slow=26, signal=9):
        """Calculate MACD"""
        ema_fast = self.df['Close'].ewm(span=fast, adjust=False).mean()
        ema_slow = self.df['Close'].ewm(span=slow, adjust=False).mean()
        
        self.df['MACD'] = ema_fast - ema_slow
        self.df['MACD_Signal'] = self.df['MACD'].ewm(span=signal, adjust=False).mean()
        self.df['MACD_Hist'] = self.df['MACD'] - self.df['MACD_Signal']
        
        return self.df
    
    def calculate_bollinger_bands(self, period=20, std_dev=2):
        """Calculate Bollinger Bands"""
        sma = self.df['Close'].rolling(window=period).mean()
        std = self.df['Close'].rolling(window=period).std()
        
        self.df['BB_Upper'] = sma + (std * std_dev)
        self.df['BB_Middle'] = sma
        self.df['BB_Lower'] = sma - (std * std_dev)
        
        return self.df
    
    def calculate_volatility(self, period=20):
        """Calculate historical volatility"""
        self.df['Volatility'] = self.df['Returns'].rolling(window=period).std()
        return self.df
    
    def get_latest_indicators(self):
        """Get latest values of all indicators"""
        if self.df.empty:
            return {}
        
        latest = self.df.iloc[-1]
        
        return {
            'Close': latest['Close'],
            'SMA_20': latest.get('SMA_20', None),
            'SMA_50': latest.get('SMA_50', None),
            'RSI': latest.get('RSI', None),
            'MACD': latest.get('MACD', None),
            'Volatility': latest.get('Volatility', None),
            'Returns': latest.get('Returns', None)
        }
    
    def get_trading_signals(self):
        """Generate trading signals based on indicators"""
        signals = []
        
        if self.df.empty or len(self.df) < 2:
            return signals
        
        latest = self.df.iloc[-1]
        prev = self.df.iloc[-2]
        
        # RSI signals
        if 'RSI' in self.df.columns:
            rsi = latest['RSI']
            if rsi < 30:
                signals.append("🟢 RSI Oversold - Potential Buy")
            elif rsi > 70:
                signals.append("🔴 RSI Overbought - Potential Sell")
        
        # Moving Average crossover
        if 'SMA_20' in self.df.columns and 'SMA_50' in self.df.columns:
            if prev['SMA_20'] < prev['SMA_50'] and latest['SMA_20'] > latest['SMA_50']:
                signals.append("🟢 Golden Cross - Bullish Signal")
            elif prev['SMA_20'] > prev['SMA_50'] and latest['SMA_20'] < latest['SMA_50']:
                signals.append("🔴 Death Cross - Bearish Signal")
        
        # MACD signals
        if 'MACD' in self.df.columns and 'MACD_Signal' in self.df.columns:
            if prev['MACD'] < prev['MACD_Signal'] and latest['MACD'] > latest['MACD_Signal']:
                signals.append("🟢 MACD Bullish Crossover")
            elif prev['MACD'] > prev['MACD_Signal'] and latest['MACD'] < latest['MACD_Signal']:
                signals.append("🔴 MACD Bearish Crossover")
        
        # Bollinger Bands
        if all(col in self.df.columns for col in ['BB_Upper', 'BB_Lower']):
            close = latest['Close']
            if close < latest['BB_Lower']:
                signals.append("🟢 Price below Lower Band - Oversold")
            elif close > latest['BB_Upper']:
                signals.append("🔴 Price above Upper Band - Overbought")
        
        return signals if signals else ["⚖️ No clear signals - Monitor closely"]
