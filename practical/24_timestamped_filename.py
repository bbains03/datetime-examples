from datetime import datetime

now = datetime.now()

fstr_file = now.strftime("%Y-%m-%d_%H-%M-%S")

filename = f"report_{fstr_file}.csv"

print(filename)
