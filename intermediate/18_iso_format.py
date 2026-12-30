from datetime import datetime

now = datetime.now()

iso_string = now.isoformat()

print(iso_string)
print(type(iso_string))

