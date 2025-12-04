from datetime import datetime
from glucose_forecast.meal_scheduler import MealScheduler
from glucose_forecast.alerts import AlertManager

class MealAwareAlerts:
    def __init__(self, scheduler: MealScheduler, alert_manager: AlertManager):
        self.scheduler = scheduler
        self.alert_manager = alert_manager

    def check_meal_alert(self, predicted_value, current_time: datetime = None):
        """Check glucose forecast relative to the next meal."""
        next_meal = self.scheduler.next_meal(current_time)
        base_alert = self.alert_manager.check_alert(predicted_value)

        if next_meal:
            meal_time, desc = next_meal
            return f"{base_alert} (Forecast before {desc} at {meal_time.strftime('%H:%M')})"
        else:
            return base_alert
