#property decorator
#class method
class Employee:
    a=1
    @classmethod#ye ak decorator haiisse instance attribute ke alawa 
    def show (cls):#class attribute print hota hai use cls asargument
        print(f"the class attribute of a is {cls.a}")
    @property
    def name(self):
        return self.ename
    @name.setter
    def name(self,value):
        self.ename=value

e=Employee()
e.a=45
e.name="hariShankar shailputri mata"
print(e.name)
e.show()