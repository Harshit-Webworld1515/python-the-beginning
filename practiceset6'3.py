s1="make a lot of money"
s2="buy now"
s3="subscribe this"
# s4="click this"
spam_comment=input("enter the words: ")
if(s1 in spam_comment or s2 in spam_comment or s3 in spam_comment):
    print("this comment is spam")
else:
    print("comment is not spam")