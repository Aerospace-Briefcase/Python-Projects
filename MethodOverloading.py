class Student:
    
    def __init__(self):
        self.name = 'Shashank'
        self.age = 11
        
        
    def add(self,a = None,b = None,c = None):
        
        if a and b and c != None:
            num1 = a + b + c
            
        elif a and b != None:
            num1 = a + b
            
        else:
            num1 = a
        
        return num1
    
    
    
    
    
a1 = Student()

print(a1.add(5))
