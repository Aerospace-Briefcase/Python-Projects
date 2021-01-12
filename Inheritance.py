class A:
    def __init__(self):
        print("In A init")
        
    def feature1(self):
        print("feature 1-A")
        
    def feature2(self):
        print("feature 2")
        
class B:
    def __init__(self):
        print("In B init")
            
    def feature1(self):
        print("feature 1-B")
        
    def feature4(self):
        print("feature 4")
        

class C(A, B):
    def __init__(self):
        super().__init__()
        print("In C init")
    def feature(self):
        super().feature1()
        

obj = C()
obj.feature()
