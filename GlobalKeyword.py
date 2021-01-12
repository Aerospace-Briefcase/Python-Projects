a = 10

def something():
    
    a = 14
    
    globals()['a'] = 50
    
    print(a)


something()
print(a)