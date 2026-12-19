class calculator:
    def __init__(self,n):
        self.n=n
    @staticmethod
    def greet():
        print("hari bol,haribol,haribol,haribol")
    def square(self):
        print(f" the square of n is{self.n*self.n}")
    def cube(self):
        print(f" the cube of n is{self.n*self.n*self.n}")
    def root(self):
        print(f"the sqroot of n is{self.n**1/2}")#symbol of sqroot

b=calculator(4)
b.square()
b.root()
b.greet()
