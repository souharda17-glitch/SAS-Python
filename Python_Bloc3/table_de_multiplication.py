#Demander à entrer un nombre
n = int(input("Table de :"))
#sans imbriquer la boucle dans la condition on peut entrer les nombres plus que 11, 12,.....
if 1 <= n <= 10:
    for i in range (1, 11):
        résultat = n * i
        print(f"{n} x {i} = {résultat}")
else:
    print("Erreur : Nombre demandé entre 1 et 10")


