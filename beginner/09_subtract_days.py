from datetime import date, timedelta 

today = date.today()

duration = timedelta(days=7)

previous_date = today - duration

print(previous_date)

