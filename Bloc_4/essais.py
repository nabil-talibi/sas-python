# Écrire une fonction 
def double(x):
    return x * 2 
print(double(6))
print(double(8) + 2)
print("=" * 30)

# print ou return
def som_1(x):
    print(x + 2)
def som_2(x):
    return x + 2
a = som_1(4)
b = som_2(4)
print("a =", a)
print("b =", b)
print("=" * 30)

# Renvoyer deux valeurs
def prix_et_remis(prix):
    return prix , prix * 0.20
prix , remis = prix_et_remis(100)
print(prix , remis)
print("=" * 30)

# Vérifier avec assert
def som(x):
    return x + 2
assert som(2)  == 4
assert som(4) == 6
assert som(2) != 8
print("tout va bien")
print("=" * 30)

# Exercices  1 :
""" Dans le deuxième exemple, pourquoi a vaut None  car la fonction print  il montre la valeur a l’écran par contre return  il la donne au programme"""