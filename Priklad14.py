zaciatok = int(input("Zadaj začiatok intervalu: "))
koniec = int(input("Zadaj koniec intervalu: "))
pocet = 0
for i in range(zaciatok, koniec + 1):
    if i % 8 == 0: 
        pocet += 1
print("Počet čísel deliteľných 8 v intervale od", zaciatok, "do", koniec, "je", pocet)