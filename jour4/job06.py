x = int(input("choissir un nombre : "))
def nombre ():
    if x < 0:
        return "le nombre est negatif"
    elif x > 0:
        return "Le nombre est positif"
    else :
        return "Le nombre est nul"
print (nombre ())