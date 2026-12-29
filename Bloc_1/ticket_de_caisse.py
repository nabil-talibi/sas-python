Article = input("Article : ")
Prix = float(input("Prix : "))
Quantité = int(input("Quantité : "))
Porsontage_Remise = int(input("Remise en % :"))
Total = float(Prix * Quantité)
Remise = Total * ( Porsontage_Remise / 100)
Total_payer = Total - Remise

print(f"Total   : {Total:2f} DH\nRemise  : {Remise:2f} DH\nÀ payer : {Total_payer:2f}DH")
