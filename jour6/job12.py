L = [7, 11, 42, 39, 2]
def croissant(L):
    taille = 0
    for x in L:
        taille += 1
    for i in range(taille - 1):
        min = i
        for j in range(i + 1, taille):
            if L[j] < L[min]:
                min = j
        temp = L[i]
        L[i] = L[min]
        L[min] = temp
    print(L)
croissant(L)
