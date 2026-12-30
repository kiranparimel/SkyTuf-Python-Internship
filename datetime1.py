import datetime

date1 = datetime.date(2026, 1, 1)
date2 = datetime.date(2026, 1, 30)

difference = date2 - date1

print("Difference between dates:", difference.days, "days")