class Employee:
    lang="python"
    salary=12000000
    def __init__(self,name,salary,lang):#dunder method whiich is automatically called startwith__
        self.name=name
        self.salary=salary
        self.lang=lang
        print("jai jai siya ram")
    def getinfo(self):
        print(f"the lang. is{self.lang}and salary is {self.salary}")
    @staticmethod
    def greet():
        print(f"good morning radhe radhe") 
# man lo ham apne object me instace attribute set krna chahu to
#ham class ke argument me pas karte h jise parametirized constructor hi kehnde     
harry=Employee("harry",12222,"jaba")
harry.name="rama rama shri ram"
# print(harry.name,harry.getinfo())
print(harry.name,harry.salary,harry.lang)