import csv
from datetime import datetime

class DataLoader:
    def __init__(self, source: str):
        """
        source: path to CSV file containing CGM data
        Expected CSV format: D-M-Y H:M,value
        Example:
        29-10-2025 14:37,3.8
        """
        self.source = source

    def load_data(self):
        data = []
        with open(self.source, "r") as f:
            reader = csv.reader(f)
            for row in reader:
                if not row or row[0].lower().startswith("timestamp"):
                    # skip header or empty lines
                    continue
                try:
                    # Parse D-M-Y H:M (no seconds)
                    ts = datetime.strptime(row[0], "%d-%m-%Y %H:%M")
                    val = float(row[1])
                    # store as (unix_timestamp, glucose_value)
                    data.append((int(ts.timestamp()), val))
                except Exception as e:
                    print(f"⚠️ Skipping row {row}: {e}")
        return data
