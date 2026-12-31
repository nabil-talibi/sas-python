def calculation(a, b):
    somme = a + b
    difference = a - b
    return somme, difference
somme, difference = calculation(12, 5)
somme, difference = calculation(5, 12)
print(f"({somme}, {difference})")