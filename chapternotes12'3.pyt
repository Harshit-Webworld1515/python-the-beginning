try:
    a=int(input("enter a integer: "))
    print(a)
except ValueError as v:#value error aane per woye wala
    print(v)#ye portion execute hoga
    print("hey man")
except Exception as e:
    print(e)
print("thank you")
