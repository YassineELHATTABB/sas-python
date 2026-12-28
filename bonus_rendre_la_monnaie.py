montant = int(input("Monnaie à rendre : "))

billets50 = montant // 50
montant = montant % 50

billets20 = montant // 20
montant = montant % 20

pieces10 = montant // 10
montant = montant % 10

pieces5 = montant // 5
montant = montant % 5

pieces2 = montant // 2
montant = montant % 2

pieces1 = montant // 1
montant = montant % 1

print(f"Billets de 50 : {billets50}")
print(f"Billets de 20 : {billets20}")
print(f"Pièces de 10 : {pieces10}")
print(f"Pièces de 5 : {pieces5}")
print(f"Pièces de 2 : {pieces2}")
print(f"Pièces de 1 : {pieces1}")