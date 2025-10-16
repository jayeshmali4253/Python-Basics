f = open("practice.py","r")
data = f.read(130)
print(data)
print(type(data))
f.close()

#reading line by line
f = open("loops.py","r")

line1 = f.readline()
print(line1)

line2 = f.readline()
print(line2)

#Writing in the file it overwrite the file means delete the data first and write a new data
f = open("practice.py","w")

f.write("heloo from the Python Devopsssss")

f.close()

append the data in file means add the data at the end of the file
f  = open("practice.py","a")

f.write("Hii Devops i am trying to learn you /n ")

f.close()

#with is modern way to do activities on file it automatically close file when error occurs 

with open("practice.py","r")as f:
    data = f.read()
    print(data)

#Deleting the file 
import os

os.remove("demo.txt")

#replace java name with python usinf fileIO
with open("pract.txt","r") as f:
    data = f.read()

new_data = data.replace("Java","python")


with open("pract.txt","w") as f:
    f.write(new_data)

#finding learning word in file

word ="learning"
with open("pract.txt","r") as f:
    data = f.read()
    if(data.find(word) == -1):
        print("Found")
    else:
        print("not Found")

#printing line number of learning word
def check_for_line():
    word = "learning"
    data = True
    line_no = 1
    with open("pract.txt","r") as f :
        while data:
            data = f.readline()
            if(word in data):
                print(line_no)
                
            line_no += 1
    return -1

check_for_line()

#checking even number in file 
def check_for_even_num():
    count = 0
    with open("pract.txt","r") as f:
       data = f.read()
    nums = data.split(",")
    for val in nums:
        if(int(val)%2 == 0):
            count += 1
    print(count)

check_for_even_num()