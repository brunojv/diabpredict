from glucose_forecast.data_loader import DataLoader
from glucose_forecast.forecast_lstm import LSTMGlucoseForecaster

def main():
    # 1. Load CGM data (with optional meal/insulin columns)
    loader = DataLoader("glucosemod.csv")
    data = loader.load_data()

    if not data:
        print("❌ No data loaded from CSV.")
        return

    # Extract glucose, meal, insulin values
    glucose = [row[1] for row in data]          # mmol/L
    meals   = [row[2] if len(row) > 2 else 0 for row in data]     # carbs or 0
    insulin = [row[3] if len(row) > 3 else 0 for row in data]     # units or 0

    # 2. Initialize LSTM forecaster
    forecaster = LSTMGlucoseForecaster(lookback=12, horizon=24, feature_count=3)

    # 3. Train on historical data
    print("📈 Training LSTM forecaster...")
    forecaster.train(glucose, meals, insulin, epochs=50)

    # 4. Predict horizon ahead using latest readings
    prediction = forecaster.predict(glucose[-12:], meals[-12:], insulin[-12:])
    print(f"✅ Forecast in 2h: {prediction:.2f} mmol/L")

if __name__ == "__main__":
    main()
