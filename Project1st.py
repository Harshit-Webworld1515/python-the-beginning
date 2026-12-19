'''
1=snake
-1=water
0=gun
'''
import random

# Generate a random number between -1, 0, or 1
computer = random.choice([-1, 0, 1])
yourstr=input("enter your choice: ")
youdict={"s":1,"w":-1,"g":0}
reversedict={1:"snake",-1:"water",0:"gun"}
you=youdict[yourstr]
print(f" you choose {reversedict[you]}\n computer choose {reversedict[computer]}")
if(computer==you):
    print("match tie")
else:
    if (computer==-1 and you==1):
        print("you win")
    elif(computer==-1 and you==0):
        print("you lose!")
    elif(computer==1 and you==-1):
        print("you lose!")
    elif(computer==1 and you==0):
        print("you won!")
    elif(computer==0 and you==-1):
        print("you won!")
    elif(computer==0 and you==1):
        print("you lose!")
    else:
        print("something went wrong")
        