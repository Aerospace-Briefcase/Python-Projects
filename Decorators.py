def div(a,b):
    return a / b


def smart_div(func):
    
    def inner(a,b):
        if a < b:
            a,b = b,a
            
        return func(a,b)
    
    return(inner)

division = smart_div(div)

print(division(3,6))
