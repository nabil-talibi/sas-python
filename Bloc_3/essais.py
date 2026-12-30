# Répéter avec for
for x in range(2, 5):
    print("tour", x)
print("=" * 30)
# Calculer un total
total = 0
for a in range(1, 5):
    total += a 
    print("tour", a,"total", total)
print("=" * 30)

# Exercices Répéter avec while
n = 1
#while n <= 3:
     
#print("n à la sortie :", n)
print("=" * 30)

#  Exercices Sauter un tour ou sortir
for b in range(1, 10):
    if b == 4 :
        continue
    if b == 8 :
        break
    print(b)
print("=" * 30)

# Exercices stop
mot  = input("Mot : ")
while True :
    if mot == "stop":
        break
    else:
        mot  = input("Mot : ")    