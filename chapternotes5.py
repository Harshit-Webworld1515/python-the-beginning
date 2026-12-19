marks={
    "harry":100,#this is key value pair
    "shubham":56,
    "rohan":23,
    1:"hariom"
}
print(marks,type(marks))
print(marks["harry"])
print(marks.items())
print(marks.keys())
print(marks.values())
marks.update({"harry":99,"raaj":100})#hamare dictionary mejo
print(marks)#nhi hai wo bhi dal javegi 
print(marks.get("harry2"))#print none 
# print(marks["harry2"])#return error 
d={}#empty dictionary
e=set()#empty set
s={15,35,27,35,36,11,27,"Shriji"}#non empty set all elements are alag hona chahiye
print(s)
#set method
print(type(s))
s.add(34)
print(s,type(s))
s.remove(35)
print(s)
j={4, 6 ,5,9}
k={1,2,3,4,7}
print(j.union(k))#union method
print(j.intersection(k))#intersection method
print(j-k)#diffrence method
print({4,6}.issubset(j))
