a=int(input("enter your number: "))
b=int(input("enter your number: "))
c=int(input("enter your number: "))
def greatest():
    if a<b and c<b:
        print("greatest number is",b)
    elif a<c and b<c:
        print("greatest number is",c)
    else:
        print("greatest number is",a)
greatest()