#class method
class Employee:
    a=1
    @classmethod#ye ak decorator haiisse instance attribute ke alawa 
    def show (cls):#class attribute print hota hai use cls asargument
        print(f"the class attribute of a is {o.a}")
o=Employee()
o.show()