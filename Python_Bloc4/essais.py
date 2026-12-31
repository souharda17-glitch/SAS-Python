#1-Dans le deuxième exemple, pourquoi a vaut None ? 
#Explique-le avec tes mots
#--> a vaut none car la fonction ne contient pas de 'return'
#--> c'est pour ça qu'elle retourne rien

#Change un assert pour qu’il soit faux
#lance le programme et lis le message en partant de la dernière ligne.

#VERIFIER AVEC assert

def double(x):
    return x * 2
assert double(5) == 10
assert double(0) == 0
assert double(-1) == -22
print("tout va bien")

#-->assert double(-1) == -22 AssertionError

#Transforme ton challenge « Mention d’une note »
#en fonction mention(note) qui renvoie un texte.

def mention(note):
    if note < 0 or note > 20:
        print("Note invalide")
    elif note >= 16:
        print("Trés bien")
    elif note >= 14:
        print("Bien")
    elif note >= 12:
        print("Assez bien")
    elif note >= 10:
        print("Passable")
    else:
        print("Non admis")

note = float(input("Une note:"))
mention(note)

