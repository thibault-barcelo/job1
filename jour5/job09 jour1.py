nom = "conserve de haricots"
prix_unitaire = 10
quantité_en_stock = 10
commande = int(input("commande : "))
nouveau_stock = quantité_en_stock + commande
inflation = prix_unitaire * 0.9
print (f"{nom}, qui coute {inflation}€ et il y en a {nouveau_stock}")