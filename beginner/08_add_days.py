from datetime import date, timedelta

today = date.today()

duration = timedelta(days=30)

future_date = today + duration

print(future_date)

