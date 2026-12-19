i=0
while i<6:
    print("Hariom namo narayna")
    i=i+1
print("haribol")
listl=["ram","shyam","radha","raman","hariwans"]
i=0
while i<len(listl):
    if listl[i]=="raman":
        i+=1
        continue
    print(listl[i])
    i+=1
#list me for loop ko kitti eaisly iterate krte h u also use on tuple &string
#for loop with list tuple and string
lst=[5,89,76,57,34]
for item in lst:
    if item==57:
     break #the break statement
    print(item)
#for loop with range function (start,stop,stepsize)
for i in range(0,4,2):
    print(i)
l=(1,4,7,3)
for item in  l:
    print(item)
else:
    print("done")