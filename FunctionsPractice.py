# Give the last character of the name.

def name_taker(name):
    return name[-1].upper()


name = input("Enter your name: ")

print(name_taker(name))

# Check whether number is odd or even.

def check_odd_or_even(num):
    return num % 2 == 0

num = int(input("Enter number: "))

if check_odd_or_even(num):
    print("IT IS EVEN!")
else:
    print("IT IS ODD!")