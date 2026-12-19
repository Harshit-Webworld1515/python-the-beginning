class animal:
    def walk(self):
      print("run fast")      
class pet(animal):
    def eat(self):
       print("eat meat")
class dog(pet):
    def bark(self):
       print("bhau bhau")
d=dog()
d.walk()