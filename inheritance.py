class Car:
    
    def __init__(self,type):
        self.type = type


    @staticmethod    
    def start():
        print("car started ...")

    @staticmethod
    def stop():
        print("car has been stop ")
    
class Innvova(Car):
    def __init__(self,name,type):
        super().__init__(type)
        self.name = name 

car1 = Innvova("Lamborghini","Electric")
car2 = Innvova("mercedees Benz","petrol")

# print(car1.start())  this will print the none beacause it do not return anything

print(car1.type)

