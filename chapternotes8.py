def avg():
    a=int(input("enter your number: "))
    b=int(input("enter your number: "))
    c=int(input("enter your number: "))
    average=(a+b+c)/3
    print(f"the avg is{average}")
avg()
#function with argument
def greet(name,ending):
    print(f"good morning,{name}")
    print(ending)
    return "done&ok"
a=greet("RadhaMadhav","thanks")
print(a)
#default argument
def custom(naam,ends="thank you"):
    print(f"good morning,{naam},{ends}")
custom("harshit")
custom("harry","love you")