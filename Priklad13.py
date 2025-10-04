print("Zaciatok intervalu je 1")
N = int(input("Zadaj koniec intervalu: "))
sucet = 0

for i in range(1, N + 1):
    if i % 2 ==0:
        sucet += i

print("Súčet parnych čísel od 1 do", N, "je", sucet)