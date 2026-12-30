from datetime import date 

today = date.today()

int_weekday = today.weekday()

name_weekday = today.strftime("%A")

print(int_weekday)

print(name_weekday)

