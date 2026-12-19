class Employee:
    lang="python"
    salary=12000000
    def getinfo(self):
        print(f"the lang. is{self.lang}and salary is {self.salary}")
    @staticmethod
    def greet():
        print(f"good morning radhe radhe")
harry=Employee()
harry.lang="js"
harry.getinfo()
#it is automatically convert into Employee.getinfo(harry)
harry.greet()#automatically convert intoEmployee.greet(harry)


