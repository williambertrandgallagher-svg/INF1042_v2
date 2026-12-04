

#Demande et variable


print("Entrez le prix de votre achat")

achat = float(input())

#si

if achat < 50:
    prix = achat
    facture = prix * 1.13
elif achat < 100:
    prix = achat * 0.90
    facture = prix * 1.13
else:
    prix = achat * 0.75
    facture = prix * 1.13

#fin
print("Votre prix de votre achat est", facture)