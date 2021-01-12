import calendar

print('\033[91m')

# print(calendar.weekheader(3))

# print(calendar.firstweekday())

# print(calendar.month(2020, 8, w=5, l=3))

# print(calendar.monthcalendar(2020, 8))

# print(calendar.calendar(2020))

arr = []

for i in range(12):
	arr += calendar.monthcalendar(2020, i + 1)

print(arr)
