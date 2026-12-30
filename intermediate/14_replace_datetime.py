from datetime import datetime 

now = datetime.now()


modified = now.replace(hour=9, minute=0, second=0, microsecond=0)

print(now)
print(modified)

