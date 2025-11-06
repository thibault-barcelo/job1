L = [10, 20, 30, 20, 10, 50, 60, 40, 80, 50, 40]
def supprimer_doublons(L):
    nouvelle_liste = []
    for x in L:
        deja_present = False
        for y in nouvelle_liste:
            if x == y:
                deja_present = True
        if not deja_present:
            nouvelle_liste.append(x)
    print(nouvelle_liste)
supprimer_doublons(L)