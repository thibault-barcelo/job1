nombre = [1,2,3,4,5]
def L(nombre):
    nombre[0], nombre[4] = nombre[4], nombre[0]
    return nombre
print (L(nombre))
L(nombre)