from functools import reduce
    

nums = [3,5,4,6,1]


evens = list(filter(lambda value : value % 2 == 0,nums))

doubled = list(map(lambda a : a * 2,evens))

sum_of_numbers = reduce(lambda num1,num2 : num1 + num2,doubled)

print(sum_of_numbers)
