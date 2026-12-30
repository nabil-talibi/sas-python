nombre = int(input("Nombre : "))
print(f"Table de : {nombre}")
for n in range(1, 11):
    multiplication = nombre * n
    print(f"{nombre} x {n} = {multiplication}")