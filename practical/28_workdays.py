from datetime import date, timedelta

today = date.today()

for i in range(7):
    day = today + timedelta(days=i)
if day.weekday() < 5: 
    print(day.strftime("%Y-%m-%d %A"))   
