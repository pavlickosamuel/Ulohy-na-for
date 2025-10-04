z = int(input("Zadaj zaciatok intervalu: "))
k = int(input("Zadaj koniec intervalu: "))
for i in range(z, k + 1):
    if i % 2 != 0:
        print(i)    