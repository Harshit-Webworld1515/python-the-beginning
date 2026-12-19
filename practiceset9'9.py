with open("this.txt")as f:
    trend=f.read()
with open ("thisnew.txt")as f:
    tained=f.read()
if(trend==tained):
    print("your file is equivalent")
else:
    print("not equivalent")
