def great(a, b):
    if a > b:
        return a
    else:
        return b
    
def greatest(a,b,c):
    big = great(a, b)
    return great(big,c)


print(greatest(5,6,6))
