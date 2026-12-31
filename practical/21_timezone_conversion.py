from datetime import datetime, timezone
from zoneinfo import ZoneInfo

utc_now = datetime.now(timezone.utc)

amer_van = utc_now.astimezone(ZoneInfo("America/Vancouver"))

asia_tokyo = utc_now.astimezone(ZoneInfo("Asia/Tokyo"))

print(utc_now)

print(amer_van)

print(asia_tokyo)

