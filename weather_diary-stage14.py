# === Stage 14: Быстрые фильтры ===
# Project: WeatherDiary
from datetime import date, timedelta


TODAY = date.today()


def parse_day_date(day: "Day") -> date:
    """Возвращает дату дня, извлекая её из строки поля даты.

    Поддерживает форматы 'YYYY-MM-DD' и 'DD.MM.YYYY'.
    """
    value = day.get("date")
    if not value:
        return TODAY
    parts = value.split("-")
    if len(parts) == 3 and len(parts[0]) == 4:
        return date.fromisoformat(value)
    parts = value.split(".")
    if len(parts) == 3:
        return date(int(parts[2]), int(parts[1]), int(parts[0]))
    return TODAY


def filter_today(records: list, today: date = TODAY) -> list:
    """Возвращает записи, относящиеся к указанному дню (по умолчанию сегодня)."""
    return [record for record in records if parse_day_date(record) == today]


def filter_this_week(records: list, today: date = TODAY) -> list:
    """Возвращает записи за семь дней до и включая указанную дату.

    По умолчанию — за текущую неделю.
    """
    start = today - timedelta(days=6)
    return [
        record
        for record in records
        if start <= parse_day_date(record) <= today
    ]


def filter_expired(records: list, today: date = TODAY) -> list:
    """Возвращает записи о днях, предшествующих указанной дате.

    По умолчанию — все дни до сегодняшнего.
    """
    return [
        record
        for record in records
        if parse_day_date(record) < today
    ]
