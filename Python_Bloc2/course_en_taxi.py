#Course en taxi
prix_compteur = float(input("Prix compteur"))
heure = int(input("Heure (0 à 23):"))

#Si le prix est négatif ou si l’heure n’existe pas
#il affiche un message d’erreur et ne calcule rien.
if prix_compteur < 0 or heure < 0 or heure > 23:
    print("Erreur : prix négatif ou heure invalide!!")
elif heure >= 20 or heure < 6:
    total = prix_compteur * 1.5
else:
    total = prix_compteur
print(f"À payer : {total:.2f} DH")






