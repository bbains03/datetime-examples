from datetime import datetime 

now = datetime.now()

formatted = now.strftime("%Y-%m-%d")

print(formatted)

full_MDY = now.strftime("%B %d, %Y")

print(full_MDY)

full_time = now.strftime("%H:%M:%S")

print(full_time)
