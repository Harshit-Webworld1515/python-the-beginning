class Employee:
    company="itc"
    name="shyama_shyam"
    salary=89000
    def show(self):
       print(f"the name of employee{self.name} and the salary is{self.salary}")
class coder():
    lang="python"
    def printlang(self):
        print(f"your selected lang is {self.lang}")

class programmer(Employee,coder):
    company="itc infotech"
    def showlang(self):
        print(f"the name is {self.name} and {self.language}")
a=Employee()
b=programmer()
b.salary=78000#instance attribute ko pahle priority dete ha
b.printlang()
b.show()
print(a.company , b.company,b.salary)

