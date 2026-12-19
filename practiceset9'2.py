import random
def game():
    print ("you are playing the game")
    score=random.randint(1,63)
    #fetch the high score
    with open("hiscore.txt") as f:
        hiscore=f.read()
        if(hiscore!=""):
            hiscore=int(hiscore)
        else:
            hiscore=0
    print(f"your score{score}")
    if (score>hiscore):
        #write this hiscore to this file
        with open("hiscore.txt","w")as f:
            f.write(str(score))
    return
game()