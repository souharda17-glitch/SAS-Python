


def prix_course(compteur, heure):
    if compteur < 0 or heure < 0 or heure > 23:
        return None
    elif heure >= 20 or heure < 6:
        total_prix = compteur * 1.5
        return total_prix
    else:
        total_prix = compteur
        return total_prix
    #print(f"A payer: {total_prix:.2f} DH")

#compteur = float(input("Prix compteur:"))
#heure = int(input("Heure (0 à 23):"))
assert prix_course(10, 19) == 10
assert prix_course(10, 20) == 15.0
assert prix_course(10, 5) == 15.0

