L = [8, 24, 27, 48, 2,16, 9, 102, 7, 84, 91]
def nombre(L, min, max):
    resultat = 1
    for x in L:
        if min <= x <= max:
            resultat *= x
    print(resultat)

nombre(L, 25, 90)