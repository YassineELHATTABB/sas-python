second = int(input("Durée en secondes : "))
hours = second // 3600
mod = second % 3600
min = mod // 60
seCond = mod % 60

print(f"{hours} h {min:0>2} min {seCond:0>2} s")

print("yassine")
