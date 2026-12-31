from datetime import date, timedelta

now = date.today()

subscription_start = date(2026, 12, 15)

expiry_date = subscription_start + timedelta(days=30)

if now < expiry_date:
    print("Subscription Active")
else:
    print("Subscription expired")
