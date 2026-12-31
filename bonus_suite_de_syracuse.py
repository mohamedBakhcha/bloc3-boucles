num = int(input("Départ : "))
max = num
etapes = 0

while num != 1:
    if num % 2 == 0:
        num //= 2
    else:
        num = num * 3 + 1

    etapes += 1
    if num > max:
        max = num

print(f"{etapes} étapes, max {max}")