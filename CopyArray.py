from numpy import *

my_array = array([3,5,1,0])
your_array = array([3,5,2,3,])

result = my_array + your_array

arr3 = my_array.copy()

my_array[2] = 2

print(arr3)
print(my_array)
print(id(arr3))
print(id(my_array))