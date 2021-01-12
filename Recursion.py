import sys

a = sys.setrecursionlimit(1000)

i = 0

def greet():
    global i
    i += 1
    print(i)
    greet()
    
greet()
