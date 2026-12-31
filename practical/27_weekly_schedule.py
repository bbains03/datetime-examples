from datetime import date, timedelta

today = date.today()

for i in range(7):
    day = today + timedelta(days=i)
    sched_list = day.strftime("%Y-%m-%d %A")
    print(sched_list)

