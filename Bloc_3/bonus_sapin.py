hauteur = int(input("hauteur : "))
espac = hauteur - 1
etoile = 1 
for n in range(hauteur):
    print(" " * espac + "*" * etoile)
    espac -= 1
    etoile += 2