import datetime

# 1. Display current date and time
now = datetime.datetime.now()
print(f"Current Date and Time: {now}")

# 2. Extract day, month, and year
print(f"Day: {now.day}")
print(f"Month: {now.month}")
print(f"Year: {now.year}")

# 3. Calculate the difference between two dates
date1 = datetime.date(2026, 1, 1)
date2 = datetime.date(2026, 12, 3)

difference = date2 - date1
print(f"Difference between {date2} and {date1}: {difference.days} days")
