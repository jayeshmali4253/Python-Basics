import random
import string

pass_len = 12

charvalues = string.ascii_letters + string.digits + string.punctuation

#list Comprehension sy= [function for i in range(n)]

password = "".join([random.choice(charvalues) for i in range(pass_len)]) # "".join() join list in single string 




# password = ""
# for i in range(pass_len):
#      password += random.choice(charvalues)

print(f"your random password is {password}")

