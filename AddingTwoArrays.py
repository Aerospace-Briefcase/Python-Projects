from array import *

a = array('i',[33,33,55,36,22])

b = a

a[2] = 254
sum_ = 0
for i in range(len(a)):
    sum_ = a[i] + b[i]
    print(sum_)
    