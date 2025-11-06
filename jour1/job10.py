montant_initial = 10000
taux_de_rendement = 10 #%
gain = montant_initial * (taux_de_rendement/100)

print (f"le montant initial est de {montant_initial}€ avec un taux de rendement de {taux_de_rendement}%")
print (f"du coup a un gain de {gain}€")
montant_initial = montant_initial + 5000
taux_de_rendement = taux_de_rendement + 2#%

gain = montant_initial * (taux_de_rendement/100)
print (f"le gain est de {gain}€ grace à un nouvelle investissement de 5000€ et un rendement de 12%")

montant_initial = montant_initial * 0.9
taux_de_rendement = taux_de_rendement - 1 #%
gain = montant_initial * (taux_de_rendement/100)

print(f"le gain est de {gain}€ car un investsseur à retirer 10% du montant et on a perdu 1% de rendement")
