"""
age = 18
if age >= 18:
    print("majeur")
else:
    print("mineur")

print(5 == 5, 5 != 3)
print(18 >= 18, 18 > 18)

note = 13
if note >= 14:
    print("bien")
elif note >= 10:
    print("passable")
else:
    print("non admis")

note = 13
print(note >= 0 and note <= 20)
print(note < 0 or note > 20)

print(17 >= 18)
print(18 >= 18)
print(19 >= 18)
"""

# exercice

num = int(input("entre un nombre : "))
if num % 2 == 0:
    print(f"{num} est un nombre Pair")
else:
    print(f"{num} est un nombre Impair")


note = 16
if note >= 10:
    print("bien")
elif note >= 14:
    print("passable")
else:
    print("non admis")


note = 13
print(note >= 0 and note <= 20)
print(note < 0 and note > 20)