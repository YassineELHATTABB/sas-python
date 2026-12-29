prix = int(input("Prix au compteur : "))
hour = float(input("Heure (0 à 23) : "))
prixtotal = prix * 1.5

if(hour >= 0 and hour <= 23 and prix > 0):
    if(hour >= 6 and hour < 20):
        print(f"{prix:.2f}")
    else:
        print(f"{prixtotal:.2f}")
else:
    print("erreur")