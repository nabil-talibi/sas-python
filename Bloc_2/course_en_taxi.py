prix = float(input("Prix au compteur : "))
heure = int(input("Heure : "))
if prix < 0 or heure < 0 or heure > 23 :
    print("Erreur prix nigatif ou bien heur invalid")
elif heure >= 20 or heure < 6 :
    prix = prix * 1.5
    print(f"À payer : {prix:.2f} DH")
else :
    prix = prix
    print(f"À payer : {prix:.2f} DH")