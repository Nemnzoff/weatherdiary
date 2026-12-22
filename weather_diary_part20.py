# === Stage 20: История изменений ===
# Project: WeatherDiary
from datetime import datetime


class DayChangeRecord:
    def __init__(self, field, old_value, new_value, timestamp):
        self.field = field
        self.old_value = old_value
        self.new_value = new_value
        self.timestamp = timestamp

    def __repr__(self):
        return (
            f"DayChangeRecord(field={self.field!r}, "
            f"old={self.old_value!r}, new={self.new_value!r}, "
            f"timestamp={self.timestamp!r})"
        )


class DayChangeHistory:
    def __init__(self):
        self._changes = []

    def add(self, field, old_value, new_value, timestamp=None):
        if timestamp is None:
            timestamp = datetime.now()
        record = DayChangeRecord(field, old_value, new_value, timestamp)
        self._changes.append(record)
        return record

    def get_changes(self):
        return list(self._changes)

    def get_changes_for_field(self, field):
        return [c for c in self._changes if c.field == field]

    def get_changes_for_date(self, date):
        return [c for c in self._changes if c.timestamp.date() == date]

    def get_last_change(self, field):
        field_changes = self.get_changes_for_field(field)
        if not field_changes:
            return None
        return field_changes[-1]

    def __len__(self):
        return len(self._changes)
