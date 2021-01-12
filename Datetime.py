#import the datetime module and the pytz module
import datetime
import pytz

#get today's date
today = datetime.date.today()

#your birthday
birthday = datetime.date(2009, 1, 11)

#days since your birth
days_since_birth = (today - birthday).days

#print it
print(days_since_birth)

print(datetime.time(11,58,58,20))

time_delta = datetime.timedelta(days=10)

print(today + time_delta)

datetime_today = datetime.datetime.now(tz=pytz.UTC)

# for tz in pytz.all_timezones:
#     print(tz)

print(datetime_today.strftime('%B %d, %Y'))

print(datetime.datetime.strptime('March 20, 2020' , '%B %d, %Y'))