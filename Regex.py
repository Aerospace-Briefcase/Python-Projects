import re

text = 'some random text . shashank-jha688@gmail.com . random string . MyName345@company.om'

pattern = re.compile("[a-zA-z-0-9  -]+@+[a-zA-z-0-9]+\.+[a-z]+")

result = pattern.findall(text)

print(result)