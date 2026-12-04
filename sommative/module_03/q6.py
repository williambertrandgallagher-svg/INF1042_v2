#Determination de temps

entree = int(input("Quel heure avez vous entrez?(format 24h)"))
sortie = int(input("Quel heure avez vous quittez?(format 24h)"))
elec = input("Est-ce que votre voiture est electrique?")

print("Heure d'arriver:", entree)
print("Heure de depart:", sortie)

#calcule de prix

temp = sortie - entree
cout = temp * 7
prix = cout * 113
prix = prix / 100

#rabais electrique

if elec == "oui" or elec == "Oui":
    rabais = prix * 0.75
else:
    rabais = prix

#fin
print("Le frais finale est :", rabais, "$")