from datetime import datetime, timezone

naive = datetime.now()
aware = datetime.now(timezone.utc)

print(naive)
print(aware)

print(naive.tzinfo)
print(aware.tzinfo)
