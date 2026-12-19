#random password fenerator
import random
import string
pass_len=8
charvalue=string.ascii_letters+string.digits+string.punctuation
password=""
print(charvalue)
for i in range(pass_len):
    password+=random.choice(charvalue)
print("your random password is: ",password)