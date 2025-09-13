import random 
import string


pass_len = 12
charValues = string.ascii_letters + string.digits 
passWord = ""
for i in range(pass_len):
    passWord += random.choice(charValues)

print("your random password is: ",passWord)