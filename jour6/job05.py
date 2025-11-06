L = [1,2,3,4,5]
print (L)
print (L[1])
def somme(L):
    L[3] = L[2] + L[4]
    return L
print(somme(L))
print (L[4])
somme(L)

