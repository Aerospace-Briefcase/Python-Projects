pos = -1

def search(list, n):
    
    l = 0
    u = len(list) - 1
    
    while l <= u:
        mid = (l+u) // 2
        
        if list[mid] == n:
            global pos
            pos= mid
            return True
        else:
            if list[mid] < n:
                l = mid + 1
            else:
                u = mid - 1
                
    return False

arr = [46,56,57,68]

number = 69

if search(arr, number):
    print("Found at",pos + 1)
else:
    print("Not Found")