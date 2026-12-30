from datetime import date, time, datetime

meeting_date = date(2027, 1, 5)
meeting_time = time(14, 30)

combined = datetime.combine(meeting_date, meeting_time)

print(combined)