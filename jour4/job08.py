type = str(input("quel est le type : "))
saison = str(input("quelle est la saison : "))
def Bio ():
    if type == "fruit" and saison == "hiver":
        print (f"orange, mandarine et kiwi")
    elif type == "fruit" and saison == "été":
        print (f"poire, fraise et cassis")
    elif type == "légume" and saison == "hiver":
        print (f"carotte, tampinambour et endive")
    elif type == "légume" and saison == "été":
        print (f"artichaut, aubergine et navet") 
Bio()