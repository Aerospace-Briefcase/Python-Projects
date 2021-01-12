
try:
    a = int(input("Enter a number: "))
    b = int(input("Enter another number: "))
    print(f"The quotient is: {a/b}")


except ZeroDivisionError as err:
    print("Infinite")


except ValueError as e:
    print(e)
