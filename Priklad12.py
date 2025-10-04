print("Zaciatok intervalu je 1")
N = int(input("Zadaj koniec intervalu: "))
sucet = 0

for i in range(1, N + 1):
    sucet += i

print("Súčet čísel od 1 do", N, "je", sucet)
