'''
c/5=(f-32)/9
'''
cel=int(input("enter celcius: "))
def conversion(cel):
   a=(9*cel/5)+32
   return a
print("the farnehite is",conversion(cel))