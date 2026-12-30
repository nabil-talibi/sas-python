nembre = int(input("Départ : "))
etape = 0
maximum = nembre
while nembre != 1:
    if nembre % 2 == 0 :
        nembre = nembre // 2
    else :
        nembre = nembre * 3 + 1
    #etape += 1
    if nembre > maximum :
        maximum = nembre
print(f"{etape} étapes, maximum {maximum}")