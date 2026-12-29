# Choisir avec if et else
age = 19
if age >= 18 :
    print("majeur")
else :
    print("mineur")
print("=" *30)

# Comparer 
print (4 == 4, 3 != 10)
print(98 <= 99, 19 > 19)
print("=" *30)

# Plusieurs cas avec elif
note = 12 
if note >= 14:
    print("bien")
elif note >= 10 :
    print("passable")
else :
    print("non admis")
print("=" *30)

# Deux conditions à la fois
note = 15
print(note >= 0 and note <= 20)
print(note < 0 or note > 20)
print("=" *30)

# Tester autour du seuil
print(12 >= 18)
print(32 >= 24)
print(17 <= 50)
print("=" *30)

# Exercices guidés
nombre = float(input("nombre : "))
if nombre % 2 == 0:
    print("Pair")
else :
    print("Impair")

# donne "Passable" car python exucut toujours la première si validée python stop le code ou bien la Condition
note = 16
if note >= 10 :
    print("Passable")
elif note >= 14 :
    print("Bien")
else :
    print("Non admis")
print(note >= 0 and note <= 20 )
print(note < 0 or note > 20)