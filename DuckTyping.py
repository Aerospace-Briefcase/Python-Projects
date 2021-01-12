class Thonny:
    
    def execute(self):
        print("Compile and Run")
        
        
class HexEdit:
    
    def execute(self):
        print("Spell check")
        print("Convention check")
        print("Compile and Run")

class Laptop:
    
    def code(self,ide):
        ide.execute()
        
        
        
ide = Thonny()

obj = Laptop()

obj.code(ide)
