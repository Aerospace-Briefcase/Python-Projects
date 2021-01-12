class A:
    def met(self):
        print("Hello A!")

class B(A):
    def met(self):
        print("Hello B!")

class C(A):
    def met(self):
        print("Hello C!")

class D(B, C):
    def met(self):
        print("Hello D!")



a = A()
b = B()
c = C()
d = D()

d.met()