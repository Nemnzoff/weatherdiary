# === Stage 12: Теги ===
# Project: WeatherDiary
from dataclasses import dataclass, field
from datetime import date
from typing import Dict, List, Iterable


@dataclass
class Day:
    date: date
    temperature: float
    precipitation: float
    wind: float
    tags: List[str] = field(default_factory=list)

    def add_tag(self, tag: str) -> None:
        if tag not in self.tags:
            self.tags.append(tag)

    def remove_tag(self, tag: str) -> None:
        if tag in self.tags:
            self.tags.remove(tag)

    def has_tag(self, tag: str) -> bool:
        return tag in self.tags


@dataclass
class WeatherDiary:
    days: Dict[date, Day] = field(default_factory=dict)

    def add_day(self, day: Day) -> None:
        self.days[day.date] = day

    def remove_day(self, day: date) -> None:
        self.days.pop(day, None)

    def get_day(self, day: date) -> Day:
        return self.days[day]

    def days_for_tag(self, tag: str) -> List[Day]:
        return [day for day in self.days.values() if day.has_tag(tag)]

    def remove_tag_from_day(self, day: date, tag: str) -> None:
        self.get_day(day).remove_tag(tag)

    def tag_exists(self, tag: str) -> bool:
        return any(day.has_tag(tag) for day in self.days.values())
