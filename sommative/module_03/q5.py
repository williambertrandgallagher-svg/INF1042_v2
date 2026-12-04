import time
import random

#variable
egal = 0
vict = 0
perd = 0
i = 1

ordi = ["Roche", "Papier", "Ciseaux"]
#loop pour continuation du jeux
while i < 2:
    v = 1
    #loop pour choix
    while v == 1:
        humain = input(f"(Choissisez {', '.join(ordi)}) ")
        if humain in ordi:
            v = 2
        else:
            print("Incorrect")
    choix = random.choice(ordi)

#gagnant
    if choix == humain:
        print("Egalite!")
        egal += 1
    elif  (humain == "Roche" and choix == "Ciseaux") or \
          (humain == "Papier" and choix == "Roche") or \
          (humain == "Ciseaux" and choix == "Papier"):

        print("Victoire!")
        vict += 1
    else:
        print("On peut pas tout gagnez.")
        perd += 1
    print("L'ordi a choisi", choix)

#stats

    print("------Statistique------")
    print("Victoires:", vict)
    print("Egalites:", egal)
    print("Defaites:", perd)

    time.sleep(5)