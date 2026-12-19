def main():
    try:
        a=int(input("enter a number: " ))
        print(a)
        return 
    except Exception as e:
        print(e)
        return
    finally:#agar ham fucttion ke bahar hai to ham sidhe print
  # print se hi finally ka kam ker sakte h hence main use in fxn
        print("chal nikal haramkutte")#har bar iska execution hoga
main()