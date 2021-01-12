num = 45 # This is a global variable

def func():
    global num  # If we didn't use the global keyword, python would create a new variable named num!
    
    num = 55
    print(num)


func()
print(num)