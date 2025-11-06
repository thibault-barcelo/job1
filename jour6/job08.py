nombre = [8, 24, 27, 48, 2,16, 9, 7, 84, 91]
def L(nombre):
    y = 0
    for x in nombre:
        if x % 2 == 0:
            y += x
    print (y)
    return y
L(nombre)