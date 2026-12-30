from datetime import datetime 

deadline = "2027-01-01"

line_date = datetime.strptime(deadline, "%Y-%m-%d")

print(line_date)

print(type(line_date))

