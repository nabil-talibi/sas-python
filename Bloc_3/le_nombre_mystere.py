
essais = 0
while True:
    nombre = int(input("Nombre :"))
    essais += 1
    if nombre <= 36 :
        print("Trop petit")
    elif nombre > 37 :
        print("Trop grand")
    else :
        print(f"Bravo, trouvé en {essais} essais")
        break