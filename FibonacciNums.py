def fib(range_of_nums):
    
    
    if range_of_nums < 0:
        print('INVALID INPUT')
    
    else:
    
        num1 = 0
        num2 = 1
        print(num1)
        print(num2)
            
        for i in range(2,range_of_nums):
            
            num3 = num1 + num2      
            num1 = num2
            num2 = num3
            
            
            if num3 > range_of_nums:
                break
            print(num3)
    

fib(987)
        

