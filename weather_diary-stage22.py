# === Stage 22: Месячный отчёт ===
# Project: WeatherDiary
import calendar
from datetime import datetime, timedelta


def build_month_ranges(year, month):
    """Returns (current_month, previous_month) as (year, month) tuples."""
    if month == 12:
        prev = (year, 12)
        nxt = (year + 1, 1)
    else:
        prev = (year, month - 1)
        nxt = (year, month + 1)
    return nxt, prev


def summarize_day(day):
    """Returns a dict of monthly totals for a list of days."""
    total_temp = 0.0
    total_precip = 0.0
    max_temp = None
    min_temp = None
    max_wind = 0.0
    max_wind_date = None
    days_count = 0
    for day in day_list:
        total_temp += day["temperature"]
        total_precip += day["precip"]
        days_count += 1
        if max_temp is None or day["temperature"] > max_temp:
            max_temp = day["temperature"]
        if min_temp is None or day["temperature"] < min_temp:
            min_temp = day["temperature"]
        if day["wind"] > max_wind:
            max_wind = day["wind"]
            max_wind_date = day["date"]
    return {
        "days": days_count,
        "avg_temp": total_temp / days_count if days_count else 0.0,
        "total_precip": total_precip,
        "max_temp": max_temp,
        "min_temp": min_temp,
        "max_wind": max_wind,
        "max_wind_date": max_wind_date,
    }


def format_month_label(year, month):
    return f"{calendar.month_name[month]} {year}"


def compare_months(current, previous):
    """Compares two monthly summaries and returns a dict of differences."""
    current_avg = current["avg_temp"]
    previous_avg = previous["avg_temp"]
    diff = current_avg - previous_avg
    pct = (diff / previous_avg * 100) if previous_avg else 0.0
    return {
        "avg_temp_diff": diff,
        "avg_temp_pct": pct,
        "precip_diff": current["total_precip"] - previous["total_precip"],
        "days_diff": current["days"] - previous["days"],
    }


def monthly_report(day_list, current_month):
    nxt, prev = build_month_ranges(current_month[0], current_month[1])
    current_summary = summarize_day(day_list)
    previous_days = [
        day for day in previous_days
        if day["date"].year == prev[0] and day["date"].month == prev[1]
    ]
    previous_summary = summarize_day(previous_days)
    comparison = compare_months(current_summary, previous_summary)
    return {
        "current": current_summary,
        "previous": previous_summary,
        "comparison": comparison,
    }
