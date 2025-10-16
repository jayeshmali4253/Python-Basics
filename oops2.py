#example for del the objects 
# class Student:

#     def __init__(self,name):
#         self.name = name

# s1 = Student("Jayesh") 

# print(s1.name)

# del(s1)

# print(s1.name)

#private method or object 

# class Person:

#     __name = "Jayesh"  #private variable not accessible outside class

#     def __hello(self): # private method not accessible outside class
    
#         print("hiiii")
    
#     def welcome(self): # access within class only 
#         self.__hello()

# p = Person()

# print(p.welcome())
# print(p.__name)