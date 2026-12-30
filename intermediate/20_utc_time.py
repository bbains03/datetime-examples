from datetime import datetime, timezone

now = datetime.now()

utc = datetime.now(timezone.utc)

print(now)
print(utc)
