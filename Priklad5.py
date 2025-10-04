zaciatok = int(input("Zadaj začiatok intervalu: "))
koniec = int(input("Zadaj koniec intervalu: "))

for i in range(zaciatok, koniec + 1):
    print( i , round(i**0.5,2))