words=["donkey","bad","ganda"]
with open("joinet.txt","r")as f:
    content=f.read()
for word in words:
  content=content.replace(word,"#"*len(word))
with open("joinet.txt","w")as f:
    f.write(content)