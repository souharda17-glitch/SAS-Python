def my_function():
    print("Hello it's me Function")

my_function()

#FUNCTIONS USE TO NOT WRITE CODE REPEATEDLY
def temp_function():
    temp = int(input("Temperature:"))
    celcius = (temp - 32) * 5 / 9
    print(celcius)


# temp_function()

def fahrenheit_celcius(fahrenheit):
    return(fahrenheit - 32) * 5 / 9
print(fahrenheit_celcius(77))
print(fahrenheit_celcius(95))
print(fahrenheit_celcius(50))


#RETURN STATEMENT
def get_greeting():
  return "Hello from a function"

message = get_greeting()
print(message)

#ECRIRE UNE FONCTION
def double(x):
    return x * 2
print(double(3))
print(double(5) + 4)

#PRINT OR RETURN
def double_affiche(x):
    print(x * 2)

def double(x):
    return x * 2

a = double_affiche(4)
b = double(4)
print("a =", a)
print("b =", b, "et b + 1 =", b + 1)

#Renvoyer deux valeurs on les sépare par une virgule 
#',' et on les range dans deux variable
def prix_et_remise(prix):
    return prix, prix * 0.2
prix, remise = prix_et_remise(100)
print(prix, remise)

#VERIFIER AVEC assert

def double(x):
    return x * 2
assert double(5) == 10
assert double(0) == 0
assert double(-1) == -2
print("tout va bien")

