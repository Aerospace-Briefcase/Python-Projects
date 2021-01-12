user_num = int(input("Enter number: "))

l1 = [num*user_num for num in range(1,11)]

for num, value in enumerate(l1):
    print(f"{user_num} * {num+1} = {value}")