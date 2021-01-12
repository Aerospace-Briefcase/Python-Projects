a = 5
b = 0

try:
    print("r opened")
    print(a/b)
    
except ZeroDivisionError as e:
    print("You can't divide by zero - ",e)

except ValueError as f:
    print("Wrong Value- ",f)
    
except Exception as g:
    print("Something went wrong")
    

finally:
    print("r closed")
    
    
