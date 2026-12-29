note = float(input("Note : "))
if note > 20 or note < 0 :
    print("Note invalide")
elif note >= 16 :
    print("Très bien")
elif note >= 14 :
    print("bien")
elif note >= 12 :
    print("Assez bien")
elif note >= 10 :
   print("Passable")
else : 
    print("Non admis") 

