# === Stage 21: Недельный отчёт ===
# Project: WeatherDiary
days = [
    {"date": "2024-06-01", "temperature": 22.5, "precipitation": 0.0, "wind": 4.2},
    {"date": "2024-06-02", "temperature": 24.1, "precipitation": 2.3, "wind": 5.6},
    {"date": "2024-06-03", "temperature": 20.8, "precipitation": 8.1, "wind": 7.9},
    {"date": "2024-06-04", "temperature": 23.4, "precipitation": 0.0, "wind": 3.1},
    {"date": "2024-06-05", "temperature": 25.7, "precipitation": 0.0, "wind": 2.8},
    {"date": "2024-06-06", "temperature": 21.3, "precipitation": 1.5, "wind": 6.4},
    {"date": "2024-06-07", "temperature": 26.9, "precipitation": 0.0, "wind": 3.7},
]

HEADINGS = ["День", "Дата", "Температура", "Осадки", "Ветер", "Характеристика"]


def find_record(day):
    hottest = max(days, key=lambda d: d["temperature"])
    coldest = min(days, key=lambda d: d["temperature"])
    wettest = max(days, key=lambda d: d["precipitation"])
    if day["date"] == hottest["date"]:
        return "самая жаркая"
    if day["date"] == coldest["date"]:
        return "самая прохладная"
    if day["date"] == wettest["date"]:
        return "самая дождливая"
    return "обычный"


def build_row(day):
    characteristic = find_record(day)
    return [
        day["date"],
        f'{day["temperature"]:.1f}°C',
        f'{day["precipitation"]:.1f} мм',
        f'{day["wind"]:.1f} м/с',
        characteristic,
    ]


def render_week_report(days):
    lines = ["".join(HEADINGS) + ""]
    for day in days:
        row = build_row(day)
        lines.append("".join(row) + "")
    return "\n".join(lines)


print(render_week_report(days))
