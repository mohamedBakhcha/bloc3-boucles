try:
    numOfDays = int(input("N : "))
    result = 0
    if numOfDays<0:
        print("days can't be negative")
    else:
        while numOfDays> 0:
            result += numOfDays
            numOfDays-=1
        print(f"Somme : {result}")
except:
    print("invalid input")
    
