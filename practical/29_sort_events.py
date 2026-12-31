from datetime import datetime

events = [
    datetime(2027, 1, 15, 9, 0),
    datetime(2027, 1, 3, 14, 30),
    datetime(2027, 1, 10, 11, 0)
]

srt_events = sorted(events)

for event in srt_events:
    print(event)


