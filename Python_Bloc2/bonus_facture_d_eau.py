
volume = float(input("Volume en m³:"))

#25 m³ = 6*2 + 14*5 + 5*8 = 122.00 DH
#20 m³ = 6*2 + 14*5 = 82.00 DH

if volume < 0:
    print("Erreur : volume négatif!!")
#les 6 premiers m³ à 2 DH chacun
elif volume <= 6:
    total = volume * 2
    print(f"À payer : {total:.2f} DH")
#les 14 suivants à 5 DH
elif volume <= 20:
    total = 6 * 2 + (volume - 6) * 5
    print(f"À payer : {total:.2f} DH")
#le reste à 8 DH
else:
    total = 6 * 2 + 14 * 5 + (volume - 20) * 8
    print(f"À payer : {total:.2f} DH")

