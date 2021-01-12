class Student:
    
    def __init__(self,name,roll):
        self.name = name
        self.roll = roll
        self.lap = self.Laptop()
        
    def show(self):
        print(self.name,self.roll)
        self.lap.show()
        
    class Laptop:
            
        def __init__(self):
            self.brand = 'dell'
            self.cpu = 'i5'
            self.ram = 2
        def show(self):
            print(self.brand,self.cpu,self.ram)
            
        
student1 = Student('shashank',14)

lap1 = Student.Laptop()

student1.show()

