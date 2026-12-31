#Un trajet en grand taxi a duré 3725 secondes. 
#Ce n’est pas facile à lire.
#Le programme demande : une durée en secondes. 
#Il affiche : la même durée en heures, minutes et secondes.

total_secondes = int(input())
heures = total_secondes // 3600
reste_secondes = total_secondes % 3600
minutes = reste_secondes // 60
reste_secondes = reste_secondes % 60

print("Durée en secondes :", total_secondes)
#print(f"Name: {name}, age: {age}")
# Name: Alice, age: 25
print(f"{heures} h {minutes} min {reste_secondes} s")


