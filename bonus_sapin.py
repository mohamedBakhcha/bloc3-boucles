hight = int(input("Hauteur : "))

for level in range(1, hight + 1):
    star = 2 * level - 1
    space = hight - level
    print(" " * space + "*" * star)
