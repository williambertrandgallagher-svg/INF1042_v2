import time
import random

#Ca va etre un loop car pourquoi pas
i = 1
nombre = [1, 2, 3, 4]
while i < 2:
    numb = random.choice(nombre)
    print(numb)
    print("C'est un 25% d'etre choisi")
    time.sleep(5)

