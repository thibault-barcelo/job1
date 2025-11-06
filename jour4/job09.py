x = int(input("Ta première note : "))
y = int(input("Ta deuxieme note : "))
z = int(input("Ta troisieme note : "))
def moyenne(x,y,z):
    if x / 3 + y / 3 + z / 3 >= 15 and x / 3 + y / 3 + z / 3 <= 20:
        return "Tres bon élève"
    elif x / 3 + y / 3 + z / 3 >= 11 and x / 3 + y / 3 + z / 3 <= 14:
        return "Bon élève"
    elif x / 3 + y / 3 + z / 3 >= 8 and x / 3 + y / 3 + z / 3 <= 11:
        return "élève moyen"
    elif x / 3 + y / 3 + z / 3 >= 0 and x / 3 + y / 3 + z / 3 <= 7:
        return "élève doit faire des efforts"
resultat = moyenne(x,y,z)
print (f"{resultat}")