def numbers(a,b):
    if a < b:
        print(f"{b} is greater than {a}")
    elif a == b:
        print("Both the numbers are equal")
    else:
        print(f"{a} is greater than {b}")
        
        
num1 = int(input("Enter number: "))
num2 = int(input("Enter second number: "))

numbers(num1,num2)
