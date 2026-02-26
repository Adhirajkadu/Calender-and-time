from datetime import date, time, datetime

today=date.today()
now=datetime.now()

print("\nToday's day is ",today)
print("\nCurrent time is ",now)

print(f"\nDate components :- Year:{today.year} Month:{today.month} Day:{today.day}")