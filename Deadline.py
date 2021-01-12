import datetime
import calendar

current_date = datetime.date.today()
strDeadline = ''
nbrDays = 0
nbrWeeks = 0
TotalDays = 0

strDeadline = input('Enter deadline (dd/mm/yyyy) - ')

deadline = datetime.datetime.strptime(strDeadline,'%d/%m/%Y').date()

TotalDays = deadline - current_date

nbrWeeks = TotalDays.days // 7
nbrDays = TotalDays.days %7

print()
print(calendar.calendar(2020))
print()
print('You have',nbrWeeks,'weeks and',nbrDays,'days left until your deadline.')
