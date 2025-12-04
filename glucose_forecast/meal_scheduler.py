from datetime import datetime

class MealScheduler:
    def __init__(self):
        self.meals = []  # list of (time, description)

    def add_meal(self, meal_time: datetime, description: str = "Meal"):
        """Add a scheduled meal."""
        self.meals.append((meal_time, description))
        self.meals.sort(key=lambda x: x[0])  # keep meals ordered

    def next_meal(self, current_time: datetime = None):
        """Return the next meal after current_time."""
        if current_time is None:
            current_time = datetime.now()
        for meal_time, desc in self.meals:
            if meal_time > current_time:
                return meal_time, desc
        return None

    def meals_today(self, current_time: datetime = None):
        """Return all meals scheduled for today."""
        if current_time is None:
            current_time = datetime.now()
        today = current_time.date()
        return [(t, d) for t, d in self.meals if t.date() == today]
