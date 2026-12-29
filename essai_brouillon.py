#1)Choisir avec if et else
age = 18
if age >= 18:   
    print("majeur")
else:
    print("mineur")

#2)Comparer
print(5 == 5, 5 != 3)
print(18 >= 18, 18 > 18)

#3)Plusieurs cas avec elif 
note = 13
if note >= 14:
    print("bien")
elif note >= 10:
    print("passable")
else:
    print("non admis")

#4)Deux conditions à la fois
note = 13
print(note >= 0 and note <= 20)
print(note < 0 or note > 20)

#5)Tester autour du seuil 
print(17 >= 18)
print(18 >= 18)
print(19 >= 18)