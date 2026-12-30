from datetime import datetime 

uploaded_at = "2027-01-05T14:30:00"

yr_hour = datetime.fromisoformat(uploaded_at)

print(yr_hour.year)
print(yr_hour.hour)