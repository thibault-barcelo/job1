
num1 = int(input("Le premier nombre est :"))
num2 = str(input("l'opération est :"))
num3 = int(input("Le second nombre est :"))
def calcul ():
    if num2 == "+":
        return (num1 + num3)
    elif num2 == "-":
        return (num1 - num3)
    elif num2 == "*":
        return (num1 * num3)
    elif num2 == "/":
        return (num1 / num3)
    elif num2 == "%":
        return (num1 % num3)
resultat = calcul ()
print (f"{resultat}")
