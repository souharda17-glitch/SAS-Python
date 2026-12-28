#Au hanout, tu dois rendre 87 DH avec le moins de billets et de pièces possible.
#Le programme demande : le montant à rendre, un nombre entier.
#Il affiche : combien de billets de 50 et de 20, et combien de pièces de 10, 5, 2 et 1.
montant = int(input("Monnaie à rendre : "))

billets_50 = montant // 50
reste = montant % 50

billets_20 = reste // 20
reste = reste % 20

pieces_10 = reste // 10
reste = reste % 10

pieces_5 = reste // 5
reste = reste % 5

pieces_2 = reste // 2
pieces_1 = reste % 2

print(f"Billets de 50 : {billets_50}")
print(f"Billets de 20 : {billets_20}")
print(f"Pièces de 10 : {pieces_10}")
print(f"Pièces de 5 : {pieces_5}")
print(f"Pièces de 2 : {pieces_2}")
print(f"Pièces de 1 : {pieces_1}")




#total_en_dh = float(input("Total à payer en DH:"))
#montant = float(input("Montant payé en DH:"))

#calcul du reste
#montant_a_rendre = montant - total_en_dh 

#if montant_a_rendre < 0 :
    #print(f"Montant insuffisant (il vous manque {-montant_a_rendre:.2f} DH)!!")
#elif montant_a_rendre == 0 :
    #print("Montant exact, aucune monnaie à rendre.")
#else:
    #print(f"Monnaie à rendre : {montant_a_rendre:.2f} DH")
   
# On garde la partie entière en DH pour les billets/pièces
#reste = int(montant_a_rendre)
#combien de billets de 50 et de 20, et combien de pièces de 10, 5, 2 et 1.
#billets_et_pieces = [50, 20, 10, 5, 2, 1]
#for val in billets_et_pieces:
    #combien de billets ou pièces val a dans reste
    #nb = reste // val
    #pour mettre à jour le montant restant à décomposer pour la boucle suivante 
    #reste = reste % val
    #afficher les billets et pièces rendues
    #if nb > 0:
        #monnaie = "billet(s)" if val >= 20 else "pièce(s)"
        #print(f"{nb} {monnaie} de {val} DH")





