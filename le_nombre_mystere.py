import random as r
nombre_secret = r.randint(10,100) #instead of the hardcoded 37
essais = 0

while True:
    try:
        nombre = int(input("Ton nombre : "))
    except ValueError:
        print("Entre un nombre entier valide.")
        continue
    essais += 1

    if nombre < nombre_secret:
        print("Trop petit")
    elif nombre > nombre_secret:
        print("Trop grand")
    else:
        print(f"Bravo, trouvé en {essais} essais")
        break
