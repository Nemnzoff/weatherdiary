# === Stage 15: Поиск дубликатов ===
# Project: WeatherDiary
import datetime
import math


def _normalize(value):
    if value is None:
        return None
    if isinstance(value, (int, float)):
        return round(math.nan_to_num(value), 2)
    if isinstance(value, str):
        return value.strip().lower()
    return value


def _normalize_date(day):
    if isinstance(day, str):
        for fmt in ("%Y-%m-%d", "%d.%m.%Y", "%d/%m/%Y", "%Y/%m/%d"):
            try:
                return datetime.datetime.strptime(day, fmt).date().isoformat()
            except ValueError:
                continue
    return day.isoformat() if isinstance(day, datetime.date) else None


def _normalize_day(day):
    if day is None:
        return None
    return {
        "date": _normalize_date(day.get("date") if isinstance(day, dict) else day),
        "temperature": _normalize(day.get("temperature") if isinstance(day, dict) else day["temperature"]),
        "precipitation": _normalize(day.get("precipitation") if isinstance(day, dict) else day["precipitation"]),
        "wind": _normalize(day.get("wind") if isinstance(day, dict) else day["wind"]),
    }


def find_duplicate_days(days):
    normalized = [_normalize_day(day) for day in days]
    seen = {}
    duplicates = []
    for index, entry in enumerate(normalized):
        if entry is None:
            continue
        key = (entry["date"], entry["temperature"], entry["precipitation"], entry["wind"])
        if key in seen and seen[key] != index:
            duplicates.append((seen[key], index))
        else:
            seen[key] = index
    return duplicates


def filter_duplicate_days(days):
    duplicates = find_duplicate_days(days)
    kept = []
    for index, entry in enumerate(days):
        normalized = _normalize_day(entry)
        if normalized is None:
            kept.append(entry)
            continue
        is_duplicate = any(
            key == (normalized["date"], normalized["temperature"], normalized["precipitation"], normalized["wind"])
            for _, dup_index in duplicates
            if dup_index == index
        )
        if not is_duplicate:
            kept.append(entry)
    return kept
