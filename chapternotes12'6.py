from module import myfun
#global keyword
a=89
def method():
    global a
    a=3
    print(a)
method()
print(a)
#enumerate function
l=[12,15,22,14]
# index=0
# for item in l:
#     print(f"the number at index {index} is: {item}")
#     index+=1
# this can be simplyfy using enumerate function
for index,item in enumerate(l):
    print(f"the number at index {index} is: {item}")
# list comprehension
# squared_list=[]
# for item in l:
#     squared_list.append(item*item)
squared_list=[i*i for i in l]
print (squared_list)




