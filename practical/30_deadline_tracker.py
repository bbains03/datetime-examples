from datetime import date

today = date.today()

deadlines = {
    "Finish fundamentals": date(2027, 1, 1),
    "Project milestone": date(2027, 1, 10),
    "Submit report": date(2027, 1, 15)
}

for task, deadline in deadlines.items():
    remaining = deadline - today
    print(f"{task}: {remaining.days} days remaining")
