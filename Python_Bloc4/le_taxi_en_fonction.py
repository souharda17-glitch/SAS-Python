def prix_course(compteur, heure):
    if compteur < 0 or not ( 0 <= heure <= 23):
        return None
    return compteur * (1.5 if heure >= 20 or heure < 6 else 1)
assert prix_course(10, 19) == 10
assert prix_course(10, 20) == 15.0
assert prix_course(10, 5) == 15.0

