# === Stage 16: Слияние записей ===
# Project: WeatherDiary
from datetime import date


def _field_value(day, field):
    return getattr(day, field, None)


def merge_days(day_a, day_b, strategy):
    winners = {}
    fields = ("temperature", "precipitation", "wind")
    for field in fields:
        value_a = _field_value(day_a, field)
        value_b = _field_value(day_b, field)
        winners[field] = _pick(value_a, value_b, strategy, field)
    return winners


def _pick(value_a, value_b, strategy, field):
    if value_a is None:
        return value_b
    if value_b is None:
        return value_a
    if strategy == "max":
        return value_a if value_a >= value_b else value_b
    if strategy == "min":
        return value_a if value_a <= value_b else value_b
    if strategy == "sum":
        return value_a + value_b
    if strategy == "average":
        return (value_a + value_b) / 2
    if strategy == "first":
        return value_a
    if strategy == "last":
        return value_b
    raise ValueError(f"Неизвестная стратегия: {strategy!r}")


def merge_days_field(day_a, day_b, field, strategy):
    return merge_days(day_a, day_b, strategy).get(field)


def pick_record(records, field, strategy):
    if not records:
        return None
    best = records[0]
    for record in records[1:]:
        value_a = _field_value(best, field)
        value_b = _field_value(record, field)
        best = record if _pick(value_a, value_b, strategy, field) is value_b else best
    return best


def merge_by_date(group, field, strategy):
    entries = [(entry["day"], entry.get(field, None)) for entry in group]
    if not entries:
        return None
    best = entries[0]
    for entry in entries[1:]:
        value_a = _field_value(best[0], field)
        value_b = entry[1]
        best = entry if _pick(value_a, value_b, strategy, field) is value_b else best
    return best[0]
