chiffre = 37
essais = 0
i = 1
while i in range(1, 38):
    n = int(input("Entrez votre nombre"))
    essais += i
    if n < 37:
        print("trop petit")
    elif n > 37:
        print("trop grand")
    elif n == 37:
            print(f"Bravo, trouvé en {essais} essais ")
            break
    
