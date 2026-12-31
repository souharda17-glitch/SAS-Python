#Pour l’exemple du total
#écris sur papier la valeur de n et de total à chaque tour
#avant de lancer le code.

total = 0
for n in range(1, 4):
    total = total + n
    print("tour", n, "total", total )

# Dans l’exemple du while, enlève n = n + 1. 
# Que va-t-il se passer ? 
# Essaie, puis arrête le programme avec Ctrl+C.

n = 1
while n <= 3:
    n = n + 1
#     #on au un message d'erreur
#     #si on déplace le 'print' selon l'identation de while la boucle ne s'arrete pas
print("n à la sortie :", n)

#De 1 à 10 : saute 4 avec continue et arrête-toi à 8 avec break. 
#Écris ce qui va s’afficher avant de lancer.


for n in range(1, 10):
    if n == 4:
        continue
    if n == 8:
        break
    print(n)


# Avec while True, demande un mot encore et encore, 
# jusqu’à ce que l’on tape « stop ». 
# Sors avec break.

while True:
    mot_de_passe = input("Enter your password")

    if mot_de_passe == "Nice_Day":
        print("Password Correct")
        break
    else:
        print(f"You entered: {mot_de_passe}")
    continue