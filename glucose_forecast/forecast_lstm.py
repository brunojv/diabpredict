import numpy as np
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense

class LSTMGlucoseForecaster:
    def __init__(self, lookback=12, horizon=24, feature_count=3):
        """
        lookback: number of past readings to use
        horizon: steps ahead to predict (24 steep is aprox 2 hours)
        feature_count: number of input features (glucose, meal, insulin)
        """
        self.lookback = lookback
        self.horizon = horizon
        self.feature_count = feature_count
        self.model = self._build_model()

    def _build_model(self):
        model = Sequential()
        model.add(LSTM(64, input_shape=(self.lookback, self.feature_count)))
        model.add(Dense(1))
        model.compile(optimizer="adam", loss="mse")
        return model

    def prepare_data(self, glucose, meals, insulin):
        """
        glucose: list of glucose readings
        meals: list of meal indicators (e.g., carbs grams or 0 if no meal)
        insulin: list of insulin indicators (e.g., units or 0 if none)
        Returns X, y for training
        """
        values = np.stack([glucose, meals, insulin], axis=1)
        X, y = [], []
        for i in range(len(values) - self.lookback - self.horizon):
            X.append(values[i:i+self.lookback])
            y.append(glucose[i+self.lookback+self.horizon])
        X = np.array(X)
        y = np.array(y)
        return X, y

    def train(self, glucose, meals, insulin, epochs=20):
        X, y = self.prepare_data(glucose, meals, insulin)
        self.model.fit(X, y, epochs=epochs, verbose=1)

    def predict(self, recent_glucose, recent_meals, recent_insulin):
        """
        recent_glucose: last `lookback` glucose readings
        recent_meals: last `lookback` meal indicators
        recent_insulin: last `lookback` insulin indicators
        """
        x_input = np.stack([recent_glucose, recent_meals, recent_insulin], axis=1)
        x_input = x_input.reshape(1, self.lookback, self.feature_count)
        return float(self.model.predict(x_input, verbose=0)[0][0])
