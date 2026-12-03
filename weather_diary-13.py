# === Stage 13: Группировка ===
# Project: WeatherDiary
from collections import Counter


def group_by_temperature(measurements):
    """Группирует замеры по температуре, подсчитывая количество замеров в каждой группе."""
    groups = Counter()

    for measurement in measurements:
        temperature = measurement.get("temperature")

        if temperature is None:
            continue

        groups[temperature] += 1

    return groups


def group_by_temperature_range(measurements, low, high):
    """Группирует замеры по диапазону температуры, подсчитывая количество замеров в каждом диапазоне."""
    groups = Counter()

    for measurement in measurements:
        temperature = measurement.get("temperature")

        if temperature is None:
            continue

        if low <= temperature <= high:
            groups[(low, high)] += 1

    return groups


def top_temperature_count(measurements, limit=1):
    """Возвращает наиболее часто встречающуюся температуру и её количество."""
    groups = group_by_temperature(measurements)

    if not groups:
        return None, 0

    most_common_temperature, count = groups.most_common(limit)[0]

    return most_common_temperature, count


def temperature_distribution(measurements, bins):
    """Группирует замеры по заданному количеству биннов температуры, подсчитывая количество замеров в каждом бине."""
    groups = Counter()

    if not measurements:
        return groups

    temperatures = [m.get("temperature") for m in measurements if m.get("temperature") is not None]

    if not temperatures:
        return groups

    min_temperature = min(temperatures)
    max_temperature = max(temperatures)
    span = max_temperature - min_temperature

    if span == 0:
        return groups

    for temperature in temperatures:
        index = int((temperature - min_temperature) / span * bins)

        if index >= bins:
            index = bins - 1

        groups[index] += 1

    return groups
