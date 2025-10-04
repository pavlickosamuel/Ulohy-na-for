print("Zaciatok intervalu je 1")
N = int(input("Zadaj koniec intervalu: "))
for i in range(1, N + 1):
    if i % 3 == 0:
        print(i)