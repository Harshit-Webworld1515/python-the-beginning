marks1=int(input("enter the marks"))
marks2=int(input("enter the marks"))
marks3=int(input("enter the marks"))
total_percentage=(marks1+marks2+marks3)/3
if(total_percentage<40 or marks1<33 or marks2<33 or marks3<33):
    print("sorry, you are fail try again",total_percentage)
else:
    print("congrats,you are pass",total_percentage)
