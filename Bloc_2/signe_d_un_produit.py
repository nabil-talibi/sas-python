nombre_1 = int(input("Nomber 1 : "))
nombre_2 = int(input("Nomber 2 : "))

if (nombre_1 > 0 and nombre_2 > 0) or (nombre_1 < 0 and nombre_2 < 0  ) :
    print("Produit positif ")
elif (nombre_1 < 0 and nombre_2 > 0) or (nombre_1 > 0 and nombre_2 < 0) :
     print("Produit négatif ")
else :
     print("Produit nul ")