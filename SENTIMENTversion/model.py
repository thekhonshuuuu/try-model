"""
Machine Learning Model Module
Handles model loading, training, and inference for stock price prediction.
"""

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.preprocessing import MinMaxScaler
import streamlit as st
import pickle
import os
from preprocess import prepare_data_for_model

# Check TensorFlow availability
TENSORFLOW_AVAILABLE = False
try:
    import tensorflow as tf
    TENSORFLOW_AVAILABLE = True
except ImportError:
    pass


@st.cache_resource
def load_or_train_model(df: pd.DataFrame, model_type: str = "LSTM (Deep Learning)"):
    """
    Load a pre-trained model or train a new one if not available.
    Automatically falls back to Random Forest if TensorFlow unavailable.
    
    Args:
        df (pd.DataFrame): Preprocessed data with features
        model_type (str): Type of model to use
    
    Returns:
        tuple: (trained model, scaler)
    """
    # Select features for model training
    feature_columns = ['Close', 'Open', 'High', 'Low', 'Volume', 
                      'SMA_20', 'EMA_20', 'RSI', 'Volatility']
    
    # Filter to only include columns that exist
    feature_columns = [col for col in feature_columns if col in df.columns]
    
    # Prepare data
    data_dict = prepare_data_for_model(df, feature_columns, sequence_length=60)
    
    # Select and train model based on type
    if model_type == "LSTM (Deep Learning)":
        if TENSORFLOW_AVAILABLE:
            try:
                model = train_lstm_model(data_dict)
            except Exception as e:
                st.warning(f"LSTM training failed: {e}. Using Random Forest instead.")
                model = train_random_forest(data_dict)
        else:
            st.warning("TensorFlow not available. Using Random Forest instead.")
            model = train_random_forest(data_dict)
    elif model_type == "Random Forest":
        model = train_random_forest(data_dict)
    elif model_type == "Gradient Boosting":
        model = train_gradient_boosting(data_dict)
    else:
        model = train_random_forest(data_dict)
    
    return model, data_dict['scaler']


def train_lstm_model(data_dict: dict):
    """
    Train an LSTM model for stock prediction.
    
    Args:
        data_dict (dict): Prepared data dictionary
    
    Returns:
        Trained LSTM model
    """
    if not TENSORFLOW_AVAILABLE:
        raise ImportError("TensorFlow not available. Install with: pip install tensorflow")
    
    try:
        from tensorflow import keras
        from tensorflow.keras.models import Sequential
        from tensorflow.keras.layers import LSTM, Dense, Dropout
        from tensorflow.keras.callbacks import EarlyStopping
        
        # Suppress TensorFlow warnings
        tf.get_logger().setLevel('ERROR')
        
        X = data_dict['X']
        y = data_dict['y']
        
        # Split data into train and validation
        split_idx = int(len(X) * 0.8)
        X_train, X_val = X[:split_idx], X[split_idx:]
        y_train, y_val = y[:split_idx], y[split_idx:]
        
        # Build LSTM model
        model = Sequential([
            LSTM(100, return_sequences=True, input_shape=(X.shape[1], X.shape[2])),
            Dropout(0.2),
            LSTM(100, return_sequences=True),
            Dropout(0.2),
            LSTM(50, return_sequences=False),
            Dropout(0.2),
            Dense(25),
            Dense(1)
        ])
        
        # Compile model
        model.compile(optimizer='adam', loss='mse', metrics=['mae'])
        
        # Early stopping to prevent overfitting
        early_stop = EarlyStopping(monitor='val_loss', patience=10, restore_best_weights=True)
        
        # Train model (with limited epochs for quick execution)
        model.fit(
            X_train, y_train,
            validation_data=(X_val, y_val),
            epochs=50,
            batch_size=32,
            callbacks=[early_stop],
            verbose=0
        )
        
        return model
    
    except ImportError:
        st.warning("TensorFlow not available. Falling back to Random Forest model.")
        return train_random_forest(data_dict)


def train_random_forest(data_dict: dict):
    """
    Train a Random Forest model for stock prediction.
    
    Args:
        data_dict (dict): Prepared data dictionary
    
    Returns:
        Trained Random Forest model
    """
    X = data_dict['X']
    y = data_dict['y']
    
    # Reshape X for sklearn (flatten the sequences)
    X_reshaped = X.reshape(X.shape[0], -1)
    
    # Train Random Forest
    model = RandomForestRegressor(
        n_estimators=100,
        max_depth=20,
        min_samples_split=5,
        min_samples_leaf=2,
        random_state=42,
        n_jobs=-1
    )
    
    model.fit(X_reshaped, y)
    
    return model


def train_gradient_boosting(data_dict: dict):
    """
    Train a Gradient Boosting model for stock prediction.
    
    Args:
        data_dict (dict): Prepared data dictionary
    
    Returns:
        Trained Gradient Boosting model
    """
    X = data_dict['X']
    y = data_dict['y']
    
    # Reshape X for sklearn
    X_reshaped = X.reshape(X.shape[0], -1)
    
    # Train Gradient Boosting
    model = GradientBoostingRegressor(
        n_estimators=100,
        learning_rate=0.1,
        max_depth=5,
        min_samples_split=5,
        min_samples_leaf=2,
        random_state=42
    )
    
    model.fit(X_reshaped, y)
    
    return model


def make_prediction(model, scaler: MinMaxScaler, data: np.ndarray, model_type: str):
    """
    Make predictions using the trained model.
    
    Args:
        model: Trained model
        scaler: Fitted MinMaxScaler
        data: Input data for prediction
        model_type: Type of model being used
    
    Returns:
        np.ndarray: Predictions
    """
    if "LSTM" in model_type:
        # LSTM expects 3D input
        predictions = model.predict(data, verbose=0)
    else:
        # Sklearn models expect 2D input
        data_reshaped = data.reshape(data.shape[0], -1)
        predictions = model.predict(data_reshaped)
        predictions = predictions.reshape(-1, 1)
    
    return predictions


def evaluate_model(model, X_test, y_test, scaler, model_type: str):
    """
    Evaluate model performance.
    
    Args:
        model: Trained model
        X_test: Test features
        y_test: Test targets
        scaler: Fitted scaler
        model_type: Type of model
    
    Returns:
        dict: Evaluation metrics
    """
    from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
    
    # Make predictions
    predictions = make_prediction(model, scaler, X_test, model_type)
    
    # Reshape if needed
    if len(predictions.shape) > 1:
        predictions = predictions.flatten()
    
    # Calculate metrics
    mse = mean_squared_error(y_test, predictions)
    rmse = np.sqrt(mse)
    mae = mean_absolute_error(y_test, predictions)
    r2 = r2_score(y_test, predictions)
    
    return {
        'MSE': mse,
        'RMSE': rmse,
        'MAE': mae,
        'R2': r2
    }


def save_model(model, filepath: str, model_type: str):
    """
    Save a trained model to disk.
    
    Args:
        model: Trained model
        filepath: Path to save the model
        model_type: Type of model
    """
    if "LSTM" in model_type:
        # Save TensorFlow model
        model.save(filepath)
    else:
        # Save sklearn model with pickle
        with open(filepath, 'wb') as f:
            pickle.dump(model, f)


def load_saved_model(filepath: str, model_type: str):
    """
    Load a saved model from disk.
    
    Args:
        filepath: Path to the saved model
        model_type: Type of model
    
    Returns:
        Loaded model
    """
    if "LSTM" in model_type:
        import tensorflow as tf
        return tf.keras.models.load_model(filepath)
    else:
        with open(filepath, 'rb') as f:
            return pickle.load(f)
