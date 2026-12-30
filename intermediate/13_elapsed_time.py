from datetime import datetime

start = datetime(2026, 12, 30, 9, 0)
end = datetime(2026, 12, 30, 11, 30)

duration = end - start

print(duration)

print(duration.total_seconds())


