
def prix_course(compteur, heure):

    com = compteur * 1.5
    if(heure >= 0 and heure <= 23 and compteur > 0):
        if(heure >= 6 and heure < 20):
            return compteur
        else:
            return com
    else:
        return "erreur"

assert int(prix_course(10, 19)) == 10
assert int(prix_course(10, 20)) == 15
assert int(prix_course(10, 5)) == 15
print("bien")
