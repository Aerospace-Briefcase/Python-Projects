class Computer:
    
    def __init__(self):
        self.name = 'j'
        self.age = 11
    def update(self):
        self.age = 45
c1 = Computer()
c2 = Computer()

c1.age = 24
c1.update()

if c1.age == c2.age:
    print("they are same")
else:
    print("they are not same")


print(c1.age,c1.name)
print(c2.age,c2.name)
