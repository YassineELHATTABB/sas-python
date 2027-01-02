def est_premier(n):
    if n == 0 or n == 1:
        return False

    i = n - 1
    while (i > 1):
        if n % i == 0:
            return False
        i = i - 1
    return True
print(est_premier(1))

#-----------------------------


def est_premier(n):
    if n == 0 or n == 1:
        return False

    i = n - 1
    while (i > 1):
        if n % i == 0:
            return False
        i = i - 1
    return True

def compter_premiers(limite):
    i = 0
    j = 0
    while (i <= limite):
        while(est_premier(i) == True):
            j = j + 1
            i = i + 1
        i = i + 1
    return j

print (compter_premiers(100))

