class Employee:
    company="itc"
    def show(self):
       print(f"the name of employee{self.name} and the salary is{self.salary}")         
# class programmer:
#     company="itc infotech"
#     def showlang(self):
#         print(f"the name is {self.name} and {self.language}")
class programmer(Employee):
    company="itc infotech"
    def showlang(self):
        print(f"the name is {self.name} and {self.company}")
class manager(programmer):
    company="golman sacs"
a=Employee()
b=programmer()
c=manager()
c.name="fattu"
c.showlang()
print(a.company , b.company,c.company)
#eg of single level and multilevel

