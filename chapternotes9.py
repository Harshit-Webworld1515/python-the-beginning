f = open("akki.txt","r")
data = f.read()
print(data)
f.close()
#the same can be written using with statement like this:
# with open("readfile.txt")as f:
#     print(f.read())
    #you dont have explicitly close the file