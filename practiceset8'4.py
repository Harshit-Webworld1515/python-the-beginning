def sum_of_n(n):
    if n==1 :
        return 1
    return n+sum_of_n(n-1)
n=int(input("enter the number: "))
a=sum_of_n(n)
print(f"you result is: {a}😀 😂")