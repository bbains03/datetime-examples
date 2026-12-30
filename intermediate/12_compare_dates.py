from datetime import date

today = date.today()
deadline = date(2027, 1, 1)

if today < deadline:
    print("Deadline Approaching")
elif today == deadline:
    print("Deadline is today")
else: 
    print("Deadline passed")
    
