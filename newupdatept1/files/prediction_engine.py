"""
Prediction Engine
LSTM and XGBoost models for stock price prediction
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
from datetime import timedelta
import warnings
warnings.filterwarnings('ignore')


class StockPredictor:
    """Stock price prediction using ML models"""
    
    def __init__(self, df, model_type="Random Forest"):
        self.df = df.copy()
        self.model_type = model_type
        self.model = None
        self.scaler = MinMaxScaler()
        self.X_train = None
        self.y_train = None
        self.X_test = None
        self.y_test = None
    
    def prepare_data(self, sequence_length=60):
        """Prepare data for training"""
        
        # Select features
        feature_cols = ['Close', 'Volume']
        
        # Add technical indicators if available
        for col in ['SMA_20', 'SMA_50', 'RSI', 'MACD', 'Volatility']:
            if col in self.df.columns:
                feature_cols.append(col)
        
        # Get data
        data = self.df[feature_cols].values
        
        # Scale data
        scaled_data = self.scaler.fit_transform(data)
        
        # Create sequences
        X, y = [], []
        
        for i in range(sequence_length, len(scaled_data)):
            X.append(scaled_data[i-sequence_length:i])
            y.append(scaled_data[i, 0])  # Predict Close price
        
        X, y = np.array(X), np.array(y)
        
        # Split train/test
        split = int(0.8 * len(X))
        self.X_train = X[:split]
        self.y_train = y[:split]
        self.X_test = X[split:]
        self.y_test = y[split:]
        
        return X, y
    
    def train_model(self):
        """Train the selected model"""
        
        if "LSTM" in self.model_type:
            self.model = self._train_lstm()
        elif "XGBoost" in self.model_type:
            self.model = self._train_xgboost()
        elif "Random Forest" in self.model_type:
            self.model = self._train_random_forest()
        else:
            self.model = self._train_gradient_boosting()
        
        return self.model
    
    def _train_lstm(self):
        """Train LSTM model"""
        try:
            import tensorflow as tf
            from tensorflow.keras.models import Sequential
            from tensorflow.keras.layers import LSTM, Dense, Dropout
            from tensorflow.keras.callbacks import EarlyStopping
            
            # Suppress TF warnings
            tf.get_logger().setLevel('ERROR')
            
            # Build model
            model = Sequential([
                LSTM(50, return_sequences=True, input_shape=(self.X_train.shape[1], self.X_train.shape[2])),
                Dropout(0.2),
                LSTM(50, return_sequences=False),
                Dropout(0.2),
                Dense(25),
                Dense(1)
            ])
            
            model.compile(optimizer='adam', loss='mse')
            
            # Train
            early_stop = EarlyStopping(monitor='val_loss', patience=5, restore_best_weights=True)
            
            model.fit(
                self.X_train, self.y_train,
                validation_data=(self.X_test, self.y_test),
                epochs=30,
                batch_size=32,
                callbacks=[early_stop],
                verbose=0
            )
            
            return model
            
        except ImportError:
            # Fallback to Random Forest
            return self._train_random_forest()
    
    def _train_xgboost(self):
        """Train XGBoost model"""
        try:
            import xgboost as xgb
            
            # Flatten sequences for XGBoost
            X_train_flat = self.X_train.reshape(self.X_train.shape[0], -1)
            X_test_flat = self.X_test.reshape(self.X_test.shape[0], -1)
            
            model = xgb.XGBRegressor(
                n_estimators=100,
                max_depth=5,
                learning_rate=0.1,
                random_state=42
            )
            
            model.fit(X_train_flat, self.y_train)
            
            return model
            
        except ImportError:
            # Fallback to Gradient Boosting
            return self._train_gradient_boosting()
    
    def _train_random_forest(self):
        """Train Random Forest model"""
        # Flatten sequences
        X_train_flat = self.X_train.reshape(self.X_train.shape[0], -1)
        
        model = RandomForestRegressor(
            n_estimators=100,
            max_depth=20,
            random_state=42,
            n_jobs=-1
        )
        
        model.fit(X_train_flat, self.y_train)
        
        return model
    
    def _train_gradient_boosting(self):
        """Train Gradient Boosting model"""
        X_train_flat = self.X_train.reshape(self.X_train.shape[0], -1)
        
        model = GradientBoostingRegressor(
            n_estimators=100,
            max_depth=5,
            learning_rate=0.1,
            random_state=42
        )
        
        model.fit(X_train_flat, self.y_train)
        
        return model
    
    def predict_future(self, days_ahead=30):
        """Predict future prices"""
        
        if self.model is None:
            raise ValueError("Model not trained")
        
        # Get last sequence
        sequence_length = self.X_train.shape[1]
        last_sequence = self.X_train[-1].copy()
        
        predictions = []
        current_sequence = last_sequence.copy()
        
        for _ in range(days_ahead):
            # Predict next value
            if "LSTM" in self.model_type:
                pred_input = current_sequence.reshape(1, sequence_length, current_sequence.shape[1])
                pred = self.model.predict(pred_input, verbose=0)[0][0]
            else:
                pred_input = current_sequence.reshape(1, -1)
                pred = self.model.predict(pred_input)[0]
            
            predictions.append(pred)
            
            # Update sequence
            new_row = current_sequence[-1].copy()
            new_row[0] = pred  # Update Close price
            
            current_sequence = np.vstack([current_sequence[1:], new_row])
        
        # Inverse transform predictions
        predictions_array = np.array(predictions).reshape(-1, 1)
        dummy = np.zeros((len(predictions), current_sequence.shape[1]))
        dummy[:, 0] = predictions_array[:, 0]
        
        predictions_original = self.scaler.inverse_transform(dummy)[:, 0]
        
        # Calculate metrics
        metrics = self.evaluate()
        
        # Generate prediction dates
        last_date = self.df.index[-1]
        prediction_dates = [last_date + timedelta(days=i+1) for i in range(days_ahead)]
        
        return {
            'predicted_price': predictions_original[-1],
            'prediction_date': prediction_dates[-1],
            'prices': predictions_original,
            'dates': prediction_dates,
            'metrics': metrics
        }
    
    def evaluate(self):
        """Evaluate model performance"""
        
        if self.model is None:
            return {}
        
        # Make predictions on test set
        if "LSTM" in self.model_type:
            y_pred = self.model.predict(self.X_test, verbose=0).flatten()
        else:
            X_test_flat = self.X_test.reshape(self.X_test.shape[0], -1)
            y_pred = self.model.predict(X_test_flat)
        
        # Calculate metrics
        rmse = np.sqrt(mean_squared_error(self.y_test, y_pred))
        mae = mean_absolute_error(self.y_test, y_pred)
        r2 = r2_score(self.y_test, y_pred)
        
        return {
            'RMSE': rmse,
            'MAE': mae,
            'R2': r2
        }
