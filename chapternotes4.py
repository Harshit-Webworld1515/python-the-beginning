friends=["apple","orange",5,3.14,False,"abhi","ruhi"]
print(friends[6])
friends[0]="rrr"
print(friends[0])#it means lists are mutablewhich can be change
print(friends[0:4]) #as unlike string
#now function
friends.append("hari")
print(friends)
l1=[1,3,9,7,4,5]
b=l1.sort()
print(l1)
# c=l1.reverse()
# print(l1)
l1.insert(3,52)
print(l1)
print(l1.pop(3))#it delete element at given index and return that elemnt
print(l1)
t=(1,3,5,7,9,3,False,"ram",9.8)
print(t.count(3))
print(t.index(7))
print(type(t))
print(len(t))