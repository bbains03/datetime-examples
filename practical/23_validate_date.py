from datetime import datetime

user_input = "2027-02-30"

try:
    parsed_date = datetime.strptime(user_input, "%Y-%m-%d")
    print(parsed_date)
except ValueError:
    print("Invalid date")

