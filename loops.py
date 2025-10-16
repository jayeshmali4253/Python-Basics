"""i = 1
while i <= 100:
    print(i)
    i+=1
i = 100
while i >= 1:
    print(i)
    i-=1
num = int(input("enter Number : "))
i = 1
while i <= 10:
    print(num*i)
    i+=1
lis = [1,4,9,16,25,36,49,64,81,100]
i = 1
while i <= len(lis):
    print(lis[i-1])
    i+=1

num = int(input("Enter any number "))

tup = (1,4,9,16,25,36,49,64,81,100)
i = 1 
while i <= len(tup):
    if(tup[i] == num):
        print(f"{num} is found on index {i}")
        break
    i+=1"""

"""tup = (1,4,9,16,25,36,49,64,81,100)

for val in tup:
    print(val, int(val**0.5))"""

"""lis = [1,4,9,16,25,36,49,64,81,100]

for val in lis:
    print(val)"""

"""num = int(input("enter number : "))
tup = (1,4,9,16,25,36,49,64,81,100)
 
ind = 0
for val in tup:
    if(val == num):
        print(f"value found at index {ind}")
    ind+=1
"""
"""for i in range(100,1,-1):
    print(i)
"""
"""num = int(input("Enter Number : "))

for i in range(1,11):
    print(i*num)
   """
"""num = int(input("Enter Number : "))
sum =0
for i in range(1,num+1):
   sum+=i
  

print("sum is ",sum)"""

"""num = int(input("enter Number : "))
sum =0
i = 0
while i <= num:
    sum+=i
    i+=1
print("the sum is ",sum)"""

num = int(input("Enter the Number : "))

fact = 1
for i in range(1,num+1):
    fact*=i

print("factorial is ",fact)