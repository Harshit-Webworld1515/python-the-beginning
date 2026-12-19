a=int(input("enter the number 1st: "))
b=int(input("enter the number 2nd: "))
if b==0:
    raise ZeroDivisionError("don't do this again")
else:
    print(a/b)