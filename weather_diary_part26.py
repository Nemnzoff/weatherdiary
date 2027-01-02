# === Stage 26: Топ записей ===
# Project: WeatherDiary
def top_n_days(records, field, n):
    """
    Возвращает список из N записей 'день' с максимальным значением
    по полю field.

    records - список слов-словарей: {'date': ..., 'temperature': ..., ...}
    field   - имя поля, по которому выбираем топ
    n       - сколько записей вернуть (n <= len(records))

    Если в записях пустые или некорректные значения по полю,
    они учитываются как минимальные (меньше любых реальных).
    """
    if not records:
        return []

    if n < 1:
        n = 1
    if n > len(records):
        n = len(records)

    def value_of(record):
        raw = record.get(field)
        try:
            return float(raw)
        except (TypeError, ValueError):
            return float('-inf')

    def sort_key(record):
        return (value_of(record), record.get('date'))

    ordered = sorted(records, key=sort_key, reverse=True)
    return ordered[:n]


if __name__ == '__main__':
    sample = [
        {'date': '2024-01-01', 'temperature': 5.0, 'precipitation': 0.0, 'wind': 3.0},
        {'date': '2024-01-02', 'temperature': -2.0, 'precipitation': 10.0, 'wind': 8.0},
        {'date': '2024-01-03', 'temperature': 12.0, 'precipitation': 2.0, 'wind': 1.0},
        {'date': '2024-01-04', 'temperature': 12.0, 'precipitation': 5.0, 'wind': 6.0},
        {'date': '2024-01-05', 'temperature': None, 'precipitation': 3.0, 'wind': 9.0},
    ]

    print('Топ-3 по температуре:')
    for day in top_n_days(sample, 'temperature', 3):
        print('  ', day['date'], day['temperature'])

    print('Топ-2 по осадкам:')
    for day in top_n_days(sample, 'precipitation', 2):
        print('  ', day['date'], day['precipitation'])

    print('Топ-3 по ветру:')
    for day in top_n_days(sample, 'wind', 3):
        print('  ', day['date'], day['wind'])
