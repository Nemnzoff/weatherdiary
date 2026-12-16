# === Stage 18: Избранное ===
# Project: WeatherDiary
from __future__ import annotations


class Day:
    """День с базовыми полями и возможностью отмечать его избранным."""

    def __init__(self, date, temperature, precipitation, wind):
        self.date = date
        self.temperature = temperature
        self.precipitation = precipitation
        self.wind = wind
        self.is_favorite = False

    def toggle_favorite(self):
        self.is_favorite = not self.is_favorite

    def mark_favorite(self):
        self.is_favorite = True

    def unmark_favorite(self):
        self.is_favorite = False


def is_favorite(day) -> bool:
    return getattr(day, "is_favorite", False)


def set_favorite(day, value: bool) -> None:
    day.is_favorite = value


def toggle_favorite(day) -> None:
    day.is_favorite = not day.is_favorite


def collect_favorites(days) -> list:
    return [day for day in days if getattr(day, "is_favorite", False)]


def add_favorite(days, day) -> list:
    if day not in days:
        days.append(day)
    return collect_favorites(days)


def remove_favorite(days, day) -> list:
    if day in days and getattr(day, "is_favorite", False):
        day.is_favorite = False
    return collect_favorites(days)


def has_favorites(days) -> bool:
    return any(getattr(day, "is_favorite", False) for day in days)


def favorite_count(days) -> int:
    return sum(1 for day in days if getattr(day, "is_favorite", False))


def find_favorite(days, date) -> Day | None:
    for day in days:
        if getattr(day, "is_favorite", False) and getattr(day, "date", None) == date:
            return day
    return None


def get_favorite(days, index: int) -> Day | None:
    favorites = collect_favorites(days)
    if 0 <= index < len(favorites):
        return favorites[index]
    return None


def set_favorite_by_index(days, index: int, value: bool) -> list:
    favorites = collect_favorites(days)
    if 0 <= index < len(favorites):
        favorites[index].is_favorite = value
        favorites = collect_favorites(days)
    return favorites


def toggle_favorite_by_index(days, index: int) -> list:
    favorites = collect_favorites(days)
    if 0 <= index < len(favorites):
        favorites[index].toggle_favorite()
        favorites = collect_favorites(days)
    return favorites
