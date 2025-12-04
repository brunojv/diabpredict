class AlertManager:
    def __init__(self, low_threshold=4.0, high_threshold=10.0):
        self.low = low_threshold
        self.high = high_threshold

    def check_alert(self, predicted_value):
        if predicted_value < self.low:
            return "⚠️ Risk of hypoglycemia!"
        elif predicted_value > self.high:
            return "⚠️ Risk of hyperglycemia!"
        return "✅ Prediction within safe range."
