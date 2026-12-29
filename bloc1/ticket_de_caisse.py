import math
article  = (input("Article : "))
prix = float(input("Prix : "))
quantite = float(input("Quantité : "))
remise = float(input("Remise en % : "))
total = prix * quantite


print(f"{quantite:.0f} x {article}")
print(f"Total : {total:.2f}")
remise = total * remise / 100
print(f"Remise : {remise:.2f}")
payer = total - remise
print(f"À payer : {payer:.2f}")