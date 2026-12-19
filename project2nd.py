import random
n=random.randint(1,100)
a=-1
guesses=0
while a!=n:
    a=int(input("guess the number :"))
    if a<n:
        print("higher number please")
        guesses+=1
    elif(a>n):
        print("lower number please")
        guesses+=1

print(f"the number is: {n} and nuber of guesses is: {guesses}")