from array import *

my_array = array('i',[5,64,36,28,32])

dup_array = array('i',[])

for i in range(len(my_array)):
    
    if i == 2:
        continue
    dup_array.append(my_array[i])
    
print(dup_array)
