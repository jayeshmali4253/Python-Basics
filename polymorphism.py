class complex :
    def __init__(self,real,image):
        self.real = real
        self.image = image
    
    def show(self):
        print(self.real, "i +", self.image ,"J")
    
    def add(self,num2):
        newReal = self.real + num2.real
        newImg  = self.image + num2.image
        return complex(newReal,newImg)

    def __sub__(self,num2):                         #Dunder Function
        newReal = self.real - num2.real
        newImg  = self.image - num2.image
        return complex(newReal,newImg)
    
num1 = complex(2,4)
num1.show()

num2 = complex(3,9)
num2.show()

num3 = num1.add(num2)
num3.show()

num4 = num1 - num2
num4.show()