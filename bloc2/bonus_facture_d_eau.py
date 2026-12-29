"""
6 m 2dh
14 m 5dh
plus 8dh
"""

vol = int(input("Volume en m³ : "))



if(vol >= 0):
    if(vol <= 6):
        sum = vol * 2
        print(f"À payer : {sum:.2f} DH")
    elif(vol <= 14):
        vol1 = vol - 6
        sum = 6 * 2 + vol1 * 5
        print(f"À payer : {sum:.2f} DH")
    else:
        vol2 = vol - 14 - 6
        sum = (6 * 2) + (14 * 5) + (vol2 * 8)
        print(f"À payer : {sum:.2f} DH")
else:
    print("erreur")