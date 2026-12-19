word="donkey"
with open("joinet.txt","r")as f:
    content=f.read()
content_new=content.replace(word,"####")
with open("joinet.txt","w")as f:
    f.write(content_new)