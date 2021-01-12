from numpy import *

arr = array([[1,2,34,5,55,6],
            [4,5,6,4,5,6]])

m = matrix('1 2 4 ; 5 6 0 ; 21 55 2')
m1 = matrix('33 56 32; 3333 56 7 ; 20 3 5')

m2  = m + m1

print(m2)