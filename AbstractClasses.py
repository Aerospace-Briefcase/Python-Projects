from abc import ABC, abstractmethod

class Computer:
    
    @abstractmethod 
    def process(self):
        pass 
        

class Laptop(Computer):
    def process(self):
        print("it is running") 
    
class WB(Computer) :
    def write(self):
        print("it is writing")
    
class Pro:
    def work(self,comp):
        
        print("Solving problems")
        comp.process()
        

obj1 = Laptop()
obj2= WB()

obj2.process()

pro1 = Pro()




pro1.work(obj2)


