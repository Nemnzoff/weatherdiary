# === Stage 23: Скользящее среднее ===
# Project: WeatherDiary
import statistics
from datetime import datetime


def _to_decimal(value):
    if value is None:
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def moving_average(records, field, window):
    values = []
    for record in records:
        number = _to_decimal(record.get(field))
        if number is None:
            continue
        values.append(number)

    if not values or window <= 0:
        return []

    averages = []
    for index in range(len(values)):
        start = max(0, index - window + 1)
        slice_values = values[start : index + 1]
        averages.append(statistics.mean(slice_values))

    return [
        {
            "date": records[index].get("date"),
            "value": averages[index],
            "window": window,
        }
        for index in range(len(averages))
    ]


def moving_average_on_days(days, field, window):
    ordered = sorted(days, key=lambda day: day.get("date"))
    return moving_average(ordered, field, window)


if __name__ == "__main__":
    sample = [
        {"date": "2024-01-01", "temperature": 5},
        {"date": "2024-01-02", "temperature": 8},
        {"date": "2024-01-03", "temperature": 6},
        {"date": "2024-01-04", "temperature": 10},
    ]
    result = moving_average_on_days(sample, "temperature", 3)
    for entry in result:
        print(entry)
