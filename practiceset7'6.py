#print pyramid
n=int(input("enter a number: "))
for i in range (1,n+1):
    print(" "*(n-i),end="")
    print("*"*(2*i-1),end="")
    print("")
#print right angle tringle
for i in range(1,n+1):
    print("*"*i)
#print hollow rectangle
for i in range (1,n+1):
    if i==1 or i==n:
        print("*"*n,end="")
    else:
        print("*",end="")
        print(" "*(n-2),end="")
        print("*",end="")
    print("")
for i in range(1,11):
    print(n*(11-i))
