import calendar
print(calendar.weekheader(3))
print()

print(calendar.firstweekday())
print()

print(calendar.month(2020, 3, 3))
print()

print(calendar.monthcalendar(2020, 3))
print()

print(calendar.calendar(2020))
print()

day_of_the_week = calendar.weekday(2020,3,19)
print(day_of_the_week)
                          
isleap = calendar.isleap(2020)

print(isleap)