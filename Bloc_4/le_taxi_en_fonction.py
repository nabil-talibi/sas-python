def prix_course(compteur, heure):
    if heure > 23 or heure < 0 or compteur < 0 :
        return "errur"
    elif heure >= 20 or heure < 6 :
        compteur = compteur * 1.5
        return compteur
    else :
        return compteur
print(prix_course(10, 19))
print(prix_course(10, 20))
print(prix_course(10, 5))
