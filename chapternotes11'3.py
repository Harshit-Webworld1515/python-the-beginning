class employee:
    a=1
    def __init__(self):
        print("constructor of employee")
class programmer(employee):
    b=2
    def __init__(self):
        print("constructor of programmer")
class manager(programmer):
    c=3
    def __init__(self):
        super().__init__()
        print("constructor of manager")
o=manager()
print(o.a,o.b,o.c)