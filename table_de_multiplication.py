num = 0
while num<=0 or  num>10 :
    try:
        num = int(input("Table de : "))
    except:
        print("please enter a valid integer")
for i in range(1,11):
    print(f"{num} x {i} = {num*i}")

        