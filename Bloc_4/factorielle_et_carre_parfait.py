def factorielle(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result
def est_carre_parfait(nombre):
    if nombre < 0 :
        return False
    i = 0
    while i * i < nombre :
        i += 1
    return i * i == nombre