"""
Future Price Prediction Module
Handles 30-day ahead price prediction using trained models.
"""

import numpy as np
import pandas as pd
from datetime import datetime, timedelta
from sklearn.preprocessing import MinMaxScaler
from preprocess import inverse_transform_predictions


def predict_future_price(model, scaler: MinMaxScaler, df: pd.DataFrame, 
                         days_ahead: int = 30, model_type: str = "LSTM (Deep Learning)") -> dict:
    """
    Predict stock price N days into the future.
    
    Args:
        model: Trained prediction model
        scaler: Fitted MinMaxScaler object
        df: DataFrame with historical data and features
        days_ahead: Number of days to predict ahead
        model_type: Type of model being used
    
    Returns:
        dict: Prediction results including price and date
    """
    # Select features (same as used in training)
    feature_columns = ['Close', 'Open', 'High', 'Low', 'Volume', 
                      'SMA_20', 'EMA_20', 'RSI', 'Volatility']
    feature_columns = [col for col in feature_columns if col in df.columns]
    
    # Get the most recent data
    sequence_length = 60
    recent_data = df[feature_columns].tail(sequence_length).values
    
    # Scale the data
    scaled_recent = scaler.transform(recent_data)
    
    # Make predictions iteratively for each future day
    predictions = []
    current_sequence = scaled_recent.copy()
    
    for _ in range(days_ahead):
        # Prepare input for prediction
        if "LSTM" in model_type:
            # LSTM expects 3D input: (samples, timesteps, features)
            input_data = current_sequence.reshape(1, sequence_length, len(feature_columns))
            pred = model.predict(input_data, verbose=0)[0][0]
        else:
            # Sklearn models expect 2D input
            input_data = current_sequence.reshape(1, -1)
            pred = model.predict(input_data)[0]
        
        predictions.append(pred)
        
        # Update sequence for next prediction
        # Create a new row with predicted value and estimated other features
        new_row = current_sequence[-1].copy()
        new_row[0] = pred  # Update Close price (assumed to be first feature)
        
        # Shift sequence and add new prediction
        current_sequence = np.vstack([current_sequence[1:], new_row])
    
    # Get the final prediction (30 days ahead)
    final_prediction = predictions[-1]
    
    # Inverse transform to get actual price
    # Create dummy array for inverse transform
    dummy = np.zeros((1, len(feature_columns)))
    dummy[0, 0] = final_prediction
    
    predicted_price = scaler.inverse_transform(dummy)[0, 0]
    
    # Calculate prediction date (30 days from last data point)
    last_date = df.index[-1]
    prediction_date = last_date + timedelta(days=days_ahead)
    
    # Calculate confidence (simplified version based on recent volatility)
    recent_volatility = df['Volatility'].tail(30).mean() if 'Volatility' in df.columns else 0.02
    confidence = calculate_confidence(recent_volatility)
    
    return {
        'predicted_price': predicted_price,
        'prediction_date': prediction_date.strftime('%Y-%m-%d'),
        'days_ahead': days_ahead,
        'confidence': confidence,
        'all_predictions': predictions
    }


def calculate_confidence(volatility: float) -> str:
    """
    Calculate prediction confidence based on market volatility.
    
    Args:
        volatility: Recent market volatility
    
    Returns:
        str: Confidence level description
    """
    if volatility < 0.01:
        return "Very High"
    elif volatility < 0.02:
        return "High"
    elif volatility < 0.03:
        return "Medium"
    elif volatility < 0.05:
        return "Low"
    else:
        return "Very Low"


def predict_multiple_horizons(model, scaler: MinMaxScaler, df: pd.DataFrame, 
                              horizons: list = [7, 14, 30], model_type: str = "LSTM (Deep Learning)") -> dict:
    """
    Predict stock prices at multiple time horizons.
    
    Args:
        model: Trained prediction model
        scaler: Fitted MinMaxScaler
        df: Historical data
        horizons: List of day counts to predict
        model_type: Type of model
    
    Returns:
        dict: Predictions for each horizon
    """
    results = {}
    
    for days in horizons:
        prediction = predict_future_price(model, scaler, df, days, model_type)
        results[f"{days}_days"] = prediction
    
    return results


def generate_prediction_confidence_interval(model, scaler: MinMaxScaler, df: pd.DataFrame,
                                           days_ahead: int = 30, model_type: str = "LSTM (Deep Learning)",
                                           n_simulations: int = 100) -> dict:
    """
    Generate confidence intervals for predictions using Monte Carlo simulation.
    
    Args:
        model: Trained model
        scaler: Fitted scaler
        df: Historical data
        days_ahead: Days to predict ahead
        model_type: Type of model
        n_simulations: Number of Monte Carlo simulations
    
    Returns:
        dict: Prediction with confidence intervals
    """
    predictions = []
    
    # Run multiple predictions with slight variations
    for _ in range(n_simulations):
        # Add small random noise to simulate uncertainty
        noise_factor = np.random.normal(1.0, 0.02)
        
        prediction = predict_future_price(model, scaler, df, days_ahead, model_type)
        predictions.append(prediction['predicted_price'] * noise_factor)
    
    predictions = np.array(predictions)
    
    return {
        'mean_prediction': np.mean(predictions),
        'median_prediction': np.median(predictions),
        'std_prediction': np.std(predictions),
        'lower_bound_95': np.percentile(predictions, 2.5),
        'upper_bound_95': np.percentile(predictions, 97.5),
        'lower_bound_68': np.percentile(predictions, 16),
        'upper_bound_68': np.percentile(predictions, 84)
    }


def create_prediction_dataframe(predictions: list, start_date: datetime, freq: str = 'D') -> pd.DataFrame:
    """
    Create a DataFrame from prediction list with proper dates.
    
    Args:
        predictions: List of predicted values
        start_date: Starting date for predictions
        freq: Frequency of predictions ('D' for daily)
    
    Returns:
        pd.DataFrame: Predictions with date index
    """
    date_range = pd.date_range(start=start_date, periods=len(predictions), freq=freq)
    
    df_predictions = pd.DataFrame({
        'Predicted_Close': predictions
    }, index=date_range)
    
    return df_predictions


def backtest_model(model, scaler: MinMaxScaler, df: pd.DataFrame, 
                   test_days: int = 30, model_type: str = "LSTM (Deep Learning)") -> dict:
    """
    Backtest the model on historical data to evaluate accuracy.
    
    Args:
        model: Trained model
        scaler: Fitted scaler
        df: Full historical data
        test_days: Number of days to test
        model_type: Type of model
    
    Returns:
        dict: Backtesting results
    """
    # Split data into train and test
    train_df = df.iloc[:-test_days]
    test_df = df.iloc[-test_days:]
    
    predictions = []
    actuals = test_df['Close'].values
    
    for i in range(test_days):
        # Use data up to current point
        current_df = df.iloc[:len(train_df) + i]
        
        # Predict next day
        pred_result = predict_future_price(model, scaler, current_df, days_ahead=1, model_type=model_type)
        predictions.append(pred_result['predicted_price'])
    
    predictions = np.array(predictions)
    
    # Calculate accuracy metrics
    mae = np.mean(np.abs(predictions - actuals))
    mse = np.mean((predictions - actuals) ** 2)
    rmse = np.sqrt(mse)
    mape = np.mean(np.abs((actuals - predictions) / actuals)) * 100
    
    return {
        'predictions': predictions,
        'actuals': actuals,
        'MAE': mae,
        'MSE': mse,
        'RMSE': rmse,
        'MAPE': mape
    }
