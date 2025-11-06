def my_long_word(nombre, chaine):
    mot = ""
    resultat = ""
    for c in chaine + " ":
        if c != " " and c != ",":
            mot = mot + c
        else:
            taille = 0
            for _ in mot:
                taille += 1
            if taille > nombre:
                if resultat != "":
                    resultat = resultat + " "
                resultat = resultat + mot
            mot = ""

    print(resultat)
my_long_word(3, "La peur est le chemin vers le côté obscur, la peur mène à la colère, la colère mène à la haine, la haine mène à la souffrance")