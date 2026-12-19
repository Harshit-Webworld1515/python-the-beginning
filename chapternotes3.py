a="harry"#multiline strng banne ke liye tripleqoute ka use krte hain
print(a)
nameshort=a[1:4]
print(nameshort)
negative=a[-4:-1]#aap isko corresponding +ve index me convert kro
print(negative)
character2=a[4]
print(character2)
print(a[:2])#agar aage kuch nhi likha hai to samjho 0 likha hai
print(len(a))
print(a.endswith("rry"))
print(a.count("r"))
print(a.startswith("ha"))#this fxn case senstive capital letter per error dega
print(a.capitalize())
print(a.replace("r","p"))
b="radhe radhe radhe radhe radhe \n shyam\"shyam\" shyam \tshyam"
print(b.title())#escape sequence character eg