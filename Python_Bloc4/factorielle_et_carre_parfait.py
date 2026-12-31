#factorielle
def factorielle(n):
    if n == 0:
        return 1 
    else:
        F = 1
        for k in range(1, n+1):
            F = F * k
        return F
print(factorielle(0))
print(factorielle(1))
print(factorielle(2))
print(factorielle(3))
print(factorielle(4))
print(factorielle(5))



import math
#carré parfait
def est_carre_parfait(nombre):
    return math.sqrt(nombre) ** 2 == nombre

print(est_carre_parfait(105))
print(est_carre_parfait(49))
print(est_carre_parfait(38))
print(est_carre_parfait(81))





        



