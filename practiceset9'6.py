with open("log.txt")as f:
    content=f.read()
if ("python"in content):
    print("word is present")
else:
    print("not present")
