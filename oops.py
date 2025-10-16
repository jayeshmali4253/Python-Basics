#class and Object  class name start with capital letter for good practice
class Student:
    name = "Jayesh Mali"

s1 = Student()
print(s1.name)

#Contructor it uses __init__ method

class Student:
    college = "RCP IMRD" #class Attribute Access using class.atrr

    def __init__(self,name,marks):   #constructor with parameter
        self.name =  name
        self.marks = marks
        print("This is Student Info ")

    def hello(self):
        print("Welcome Student ",self.name)

    def Marks(self): #Method Creating 
        return self.marks

s1 = Student("Jayesh Mali",88)
print("Name is ",s1.name," Marks are ",s1.marks)

s2 =Student("Suresh Mali",90) 
print("Name is ",s2.name,"Marks are ",s1.marks)

print(Student.college)

s1.hello()
print(s1.Marks())  # Method call

#to get the avg of marks of student 
class Student:

    def __init__(self,name,mark1,mark2,mark3):
        self.name = name 
        self.mark1 = mark1
        self.mark2 = mark2
        self.mark3 = mark3

    def average(self):
        avg = (self.mark1 + self.mark2 + self.mark3) / 3  #claculating avg
        print(avg)

s1 = Student("Jayesh",88,98,91)
s1.average()


#use of static method and printing average
class Student :

    def __init__(self,name,marks):
        
        self.name = name
        self.marks = marks

    @staticmethod     #it is use to no use of self attribute
    def Demo():
        print("demo static method")
    
    def avg(self):
        sum = 0
        for val in self.marks:
            sum+=val
        print(f"The Student Name is {self.name} and avrage marks is {sum/3:.2f}") #to only print 2 values after poinjn ex 22.34
    
s1 = Student("jayesh",[99,93,98])
s1.avg()
s1.Demo()

#create account class debit and credit method and printing the balance

class Account:
    
    def __init__(self,bal,acc):

        self.balance = bal
        self.account_no = acc
    
    def debit(self,amount):
        self.balance-=amount
        print(f"Rs. {amount} is debited from your account ")
        print("total balance is ",self.get_balanace())

    def credit(self,amount):
        self.balance+=amount
        print(f"Rs. {amount} is credited to your account ")
        print("total balance is ",self.get_balanace())

    def  get_balanace(self):
        return self.balance


acc = Account(10000,12345)
acc.debit(3000)
acc.credit(4000)
    