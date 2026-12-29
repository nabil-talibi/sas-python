# Une variable garde une valeur
prenom = "Nabil"
age = 23
print (prenom, age)
age = 24
print (prenom, age)
print("=" *30)

# Le type change tout
print("20" + "30") 
print(int("15")+ int("45"))    
print(float("12.5")+3)
print("=" *30)

# Demander une valeur
age = int(input("Ton age : "))
print(age - 1)
print("=" *30)

# Calculer
import math
print(20+5 + 4/2+(5*4))
print(5**2, math.sqrt(4))
print("=" *30)

# Afficher proprement
name = input("wath is your name ?\n ")
print(f"Hello {name}")
prix = 12.577777777
print(f"Prix : {prix:.2f}")
print("=" *30)


# le type de 12 est intigre
# le type de "12" est string
# le type de 12.5 est float
print(type(12))
print(type("12"))
print(type(12.5))
print("=" *30)

number = int(input("entr a number : "))
number1 = number * 2
print(f"the number is {number1}")