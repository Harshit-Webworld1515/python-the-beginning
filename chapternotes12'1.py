from typing import List,Tuple,Dict,Union
# walrus operator
if (a:=len(input("enter a word: ")))<5:
    print(f"correct diye ho be{a}")
#type definition in pyhon
n:int=5
name:str="Hariom"
def sum(a:int,b:int)->int:#easy to find ki kon sa fxn kon 
    return a+b#si value return ker rha
print(sum(3,4))
# list of integer
number: list[int]=[1,23,34,45,19]
# tuple of string integer
person:tuple[str,int]=("radhe radhe","shyam",34,54,52)
# dictionary with string and int key value
oxford:dict[str,int]={"alice":12,"radhe":108}
# union type of variable that can hold multiple type
student:Union[int,str]=("IDIB230123")
student=(12346543)#also valid