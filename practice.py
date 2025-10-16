# to check area and perimeter of an circle
class Circul:
    def __init__(self,radius):
        self.radius = radius

    def area(self):
        return (22/7)  * self.radius**2

    def perimeter(self):
        return 2*(22/7)* self.radius
    
c1 = Circul(21)
print(c1.area())
print(c1.perimeter())

# just employee task using inheritance and super()

class Employee:
    def __init__(self,role,dept,salary):
        self.role = role
        self.dept = dept
        self.salary = salary


class Engineer(Employee):
    def __init__(self,name,age,role,dept,salary):
        self.name = name
        self.age = age
        super().__init__(role,dept,salary)

        

    def showDetails(self):
        print("Role is = ",self.role),
        print("department = " , self.dept),
        print("salary is = ",self.salary ),
        print("name is = ",self.name)
        print("age is  = ",self.age)

c1 = Engineer("jayesh",22,"system Engineer","IT",31000,)
c1.showDetails()

class Order:
    def __init__(self,item,price):
        self.item = item
        self.price = price

    def __gt__(self,odr2):
        return self.price > odr2.price


odr1  = Order("chips",10)
odr2 = Order("colgatge",50)
print(odr1 > odr2)