x = int(input("Donne ton nombre : "))
def pair_impair():
    if x < 0:
        return "Ce nombre n'est pas un entier positif"
    elif x % 2 == 0:
        return "Ce nombre est paire"
    else:
        return "Ce nombre est impaire"
y = pair_impair()
print(f"{y}")