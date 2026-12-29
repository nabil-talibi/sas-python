Volume = float(input("Volume en m³ : "))
if Volume <= 0 :
    print("Ereur")
elif Volume <= 6:
    prix = Volume * 2
    print(f"À payer : {prix:.2f} DH")
elif Volume <= 20 :
    prix = (6 * 2) + (Volume - 6) * 5
    print(f"À payer : {prix:.2f} DH")
else :
    prix = (6 * 2) + (14 * 5) + (Volume - 20) * 8
    print(f"À payer : {prix:.2f} DH")