def factorielle(n):
    if n == 0:
        return 1
    i = n - 1
    while(i > 1):
        n = n * i
        i = i - 1
    return n
        
print (factorielle(5))



#-------------------------

def est_carre_parfait(nombre):
    if nombre == 0:
        return True
    i = 1
    while(i <= nombre // 2):
        res = i * i
        if(res == nombre):
            return (True)
        i = i + 1
    return (False)

print(est_carre_parfait(0))
print(est_carre_parfait(8))
print(est_carre_parfait(81))




# def est_carre_parfait(nombre):
#     if nombre < 0 :
#         return False
    
#     for i in range (0, nombre + 1):
#         if i * i == nombre :
#             return True
#     return False
# print(est_carre_parfait(49))
# print(est_carre_parfait(50))

