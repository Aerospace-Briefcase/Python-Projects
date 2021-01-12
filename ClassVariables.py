class Car:
    wheels = 4
    def __init__(self):
        self.company = 'Ferrari'
        self.speed = 200
        
        
car = Car()

car.speed = 350

Car.wheels = 5

print(car.speed,car.company,car.wheels)

