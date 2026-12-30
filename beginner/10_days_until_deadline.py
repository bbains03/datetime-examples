from datetime import date

today = date.today()

deadline = date(2027, 1, 1)

remaining =  deadline - today

print(f"Days remaining: {remaining.days}")


