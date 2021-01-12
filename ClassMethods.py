class Student:
    
    school = 'DPS'
    
    def __init__(self,m1,m2,m3):
        self.m1= m1
        self.m2 = m2
        self.m3 = m3
        
    def avg(self):
         return (self.m1 + self.m2 + self.m3) / 3
    
    @classmethod
    def getSchool(cls):
        return cls.school
    
    @staticmethod
    def info():
        a= "This is Student class.. in abc module"
        return a
        
    
s1 = Student(10,10,10)
s2 = Student(35,29,19)



print(Student.info())

