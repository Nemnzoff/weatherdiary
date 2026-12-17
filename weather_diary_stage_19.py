# === Stage 19: Статусы записей ===
# Project: WeatherDiary
import datetime

DAY_STATUS = [
    "draft",
    "measured",
    "finalized",
    "archived",
]

TRANSITIONS = {
    "draft": {"measured"},
    "measured": {"draft", "finalized"},
    "finalized": {"archived"},
    "archived": set(),
}


def is_valid_transition(current, target):
    if current not in TRANSITIONS:
        return False
    return target in TRANSITIONS[current]


def can_transition(day, target):
    return is_valid_transition(day.status, target)


def promote(day, target):
    if not can_transition(day, target):
        raise ValueError(
            f"Недопустимый переход: {day.status} -> {target}. "
            f"Допустимые: {TRANSITIONS[day.status]}"
        )
    day.status = target
    return day
