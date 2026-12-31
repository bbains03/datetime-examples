import os 
from datetime import datetime

timestamp = os.path.getmtime("README.md")

new_ts = datetime.fromtimestamp(timestamp)

print(new_ts)
