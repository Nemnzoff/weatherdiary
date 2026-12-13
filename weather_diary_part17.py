# === Stage 17: Массовое обновление ===
# Project: WeatherDiary
from datetime import date, datetime


class WeatherDiaryBatchUpdate:
    def __init__(self, days):
        self._days = days

    def _find(self, day):
        for candidate in self._days:
            if candidate.date == day.date:
                return candidate
        return None

    def preview(self, predicate, changes):
        preview = []
        for day in self._days:
            if not predicate(day):
                continue
            modified = dict(day.__dict__)
            if changes is not None:
                for name, value in changes.items():
                    modified[name] = value
            preview.append((day, modified))
        return preview

    def apply(self, predicate, changes):
        applied = []
        for day in self._days:
            if not predicate(day):
                continue
            for name, value in changes.items():
                setattr(day, name, value)
            applied.append(day)
        return applied


def build_day(date_value, temperature=0.0, precipitation=0.0, wind=0.0):
    return Day(date_value, temperature, precipitation, wind)


class Day:
    def __init__(self, date_value, temperature=0.0, precipitation=0.0, wind=0.0):
        self.date = date_value
        self.temperature = temperature
        self.precipitation = precipitation
        self.wind = wind


def read_measurements(path):
    days = []
    with open(path, "r", encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if not line:
                continue
            parts = line.split(";")
            if len(parts) < 4:
                continue
            day = Day(
                datetime.strptime(parts[0], "%Y-%m-%d").date(),
                float(parts[1]),
                float(parts[2]),
                float(parts[3]),
            )
            days.append(day)
    return days


def read_measures(path):
    days = []
    with open(path, "r", encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if not line:
                continue
            parts = line.split(";")
            if len(parts) < 4:
                continue
            day = Day(
                datetime.strptime(parts[0], "%Y-%m-%d").date(),
                float(parts[1]),
                float(parts[2]),
                float(parts[3]),
            )
            days.append(day)
    return days


def read_measures_to_list(path):
    days = []
    with open(path, "r", encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if not line:
                continue
            parts = line.split(";")
            if len(parts) < 4:
                continue
            day = Day(
                datetime.strptime(parts[0], "%Y-%m-%d").date(),
                float(parts[1]),
                float(parts[2]),
                float(parts[3]),
            )
            days.append(day)
    return days


def read_measures_from_file(path):
    days = []
    with open(path, "r", encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if not line:
                continue
            parts = line.split(";")
            if len(parts) < 4:
                continue
            day = Day(
                datetime.strptime(parts[0], "%Y-%m-%d").date(),
                float(parts[1]),
                float(parts[2]),
                float(parts[3]),
            )
            days.append(day)
    return days
