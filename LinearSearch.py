pos = -1

def search(list, number):
    
    for i in range(len(list)):
        if list[i] == number:
            global pos
            pos = i
            return True
        
    return False

arr =  [67,416,46,49,68]
number = 68


if search(arr, number):
    print("Found in position",pos)
    
else:
    print("Not Found")


