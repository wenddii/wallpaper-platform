from datetime import date

START_DATE = date(2026, 1, 1)

def get_today_day_number():
    today = date.today()
    diff = (today - START_DATE).days
    return (diff % 30) + 1
