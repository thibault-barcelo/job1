nom = "pastabox" #str
prix_unitaire = 10.1 #float
quantité_en_stock = 8 #int
nouveau_stock = int(input("entrer la quantité = "))
somme = quantité_en_stock + nouveau_stock 
print (somme)
nouveau_prix = float (prix_unitaire / 0.9)
produit = nouveau_prix 
print (f"le produit {nom} à pour prix {produit}€ et il y en a {somme}")