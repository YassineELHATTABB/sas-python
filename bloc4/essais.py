# def double(x):
#     return x * 2

# print(double(4))
# print(double(10) + 1)

#------------------------

# def double_affiche(x):
#     print(x * 2)

# def double(x):
#     return x * 2

# a = double_affiche(4)
# b = double(4)
# print("a =", a)
# print("b =", b, "et b + 1 =", b + 1)

#------------------------

# def prix_et_remise(prix):
#     return prix, prix * 0.2

# prix, remise = prix_et_remise(100)
# print(prix, remise)

# def total(allo):
#     return allo, allo + 10
# allo, sum = total(100)
# print(allo, sum)

#-----------------------------

# def double(x):
#     return x * 2

# assert double(0) == 0
# assert double(4) == 8
# assert double(-1) == -2
# print("tout va bien")

#---------------------------
note = float(input("Note sur 20 : "))
def mention(note):

    if(note >= 0 and note <= 20):
        if(note >= 16):
            print("Très bien")
        elif(note >= 14):
                print("Bien")
        elif(note >= 12):
                print("Assez bien")
        elif(note >= 10):
                print("Passable")
        else:
            print("Non admis")
    else:
        print("Note invalide")
mention(note)