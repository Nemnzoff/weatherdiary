# === Stage 24: Рекорды периода ===
# Project: WeatherDiary
from datetime import date

RECORD_KEY = "record"


def _max_temp(records):
    best = None
    for record in records:
        if best is None or record[TEMP_KEY] > best[TEMP_KEY]:
            best = record
    return best


def _max_rain(records):
    best = None
    for record in records:
        if best is None or record[RAIN_KEY] > best[RAIN_KEY]:
            best = record
    return best


def _max_wind(records):
    best = None
    for record in records:
        if best is None or record[WIND_KEY] > best[WIND_KEY]:
            best = record
    return best


def find_records(days):
    records = [
        {
            RECORD_KEY: date,
            TEMP_KEY: day["temperature"],
            RAIN_KEY: day["rain"],
            WIND_KEY: day["wind"],
        }
        for date, day in days
    ]
    return {
        "temperature": _max_temp(records),
        "rain": _max_rain(records),
        "wind": _max_wind(records),
    }


TEMP_KEY = "temperature"
RAIN_KEY = "rain"
WIND_KEY = "wind"
