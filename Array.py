from array import *

vals = array('i',[4,3,67,5])

vals1 = array(vals.typecode,(a * a for a in vals))



for nums in vals:
    print(nums)
    

i = 0

while i < len(vals1):
    print(vals1[i])
    i += 1

