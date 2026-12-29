num1 = int(input("Premier nombre : "))
num2 = int(input("Premier nombre : "))

if(num1 == 0 or num2 ==0):
    print("Produit nul")
elif((num1 > 0 and num2 > 0) or (num1 < 0 and num2 < 0)):
    print("Produit positif")
else:
    print("Produit négatif")