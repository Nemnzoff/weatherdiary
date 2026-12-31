# === Stage 25: Серии по дням ===
# Project: WeatherDiary
from collections import Counter


def group_consecutive_days(days):
    """Группирует дни в серии подряд идущих дней.

    Сортирует дни по дате и объединяет те, где между соседними
    числами есть ровно один переход по дням недели.

    Args:
        days: итерируемый объект с объектами 'день'.

    Returns:
        список списков, где каждый внутренний список - это серия дней.
    """
    if not days:
        return []

    ordered = sorted(days, key=lambda day: day.date.toordinal())

    series = []
    current = [ordered[0]]

    for next_day in ordered[1:]:
        gap = next_day.date.toordinal() - current[-1].date.toordinal()
        if gap == 1:
            current.append(next_day)
        else:
            series.append(current)
            current = [next_day]

    series.append(current)
    return series


def find_record(series, action):
    """Находит рекорд серии по заданному действию.

    Args:
        series: список дней (результат group_consecutive_days).
        action: строка с именем метода на объекте 'день'.

    Returns:
        день с экстремальным значением по действию или None.
    """
    if not series:
        return None

    best = series[0]
    values = [getattr(day, action) for day in series]

    if all(v is None for v in values):
        return None

    if action.startswith("max"):
        best = series[max(range(len(series)), key=lambda i: values[i])]
    else:
        best = series[min(range(len(series)), key=lambda i: values[i])]

    return best


def find_streak(series, predicate):
    """Находит самую длинную подсерии, удовлетворяющую предикату.

    Args:
        series: список дней (результат group_consecutive_days).
        predicate: функция, принимающая день и возвращающая bool.

    Returns:
        список дней максимальной длины, удовлетворяющих предикату.
    """
    best_streak = []
    current_streak = []

    for day in series:
        if predicate(day):
            current_streak.append(day)
        else:
            if len(current_streak) > len(best_streak):
                best_streak = current_streak
            current_streak = []

    if len(current_streak) > len(best_streak):
        best_streak = current_streak

    return best_streak


def summarize_series(series):
    """Собирает сводку по серии: максимумы, минимумы и длинные серии.

    Args:
        series: список дней (результат group_consecutive_days).

    Returns:
        словарь со сводкой по серии.
    """
    if not series:
        return {}

    summary = {
        "length": len(series),
        "max_temperature": None,
        "min_temperature": None,
        "max_precipitation": None,
        "wind_streak": [],
        "hot_streak": [],
    }

    summary["max_temperature"] = find_record(series, "temperature")
    summary["min_temperature"] = find_record(series, "temperature")
    summary["max_precipitation"] = find_record(series, "precipitation")

    summary["wind_streak"] = find_streak(
        series, lambda day: day.wind is not None and day.wind > 0
    )
    summary["hot_streak"] = find_streak(
        series, lambda day: day.temperature is not None and day.temperature > 15
    )

    return summary
