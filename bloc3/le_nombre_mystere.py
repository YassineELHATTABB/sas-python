i = 0
while True:
    i = i + 1
    num = int(input("Ton nombre : "))
    if(num > 37):
        print("Trop grand")
    elif(num < 37):
        print("Trop petit")
    else:
        print(f"Bravo, trouvé en {i} essais")
        break
