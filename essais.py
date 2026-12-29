#Exercices guidés
#1)Demander un nombre et dis s’il est pair ou impair
n = int(input("Nombre:"))
if n % 2 == 0:
    print("Pair")
else:
    print("Impair")

#0 pair, 7 impair, -4 pair
#17 impair, 18 pair, 19 impair

#3)Écris le test note >= 10 avant le test note >= 14.
#Que donne 16 ? Pourquoi ?

note = 16
if note >= 10:
    print("passable")
elif note >= 14:
    print("bien")
else:
    print("non admis")

#4)Écris la condition « la note est entre 0 et 20 »
#puis la condition contraire.

note = float(input("Note:"))
print(note >= 0 and note <= 20)
print(note < 0 or note > 20)



