print("Zaciatok intervalu je 0")
N = int(input("Zadaj koniec intervalu: "))
for i in range(0, N + 1): 
    if i % 4 == 0: 
        print(i) 
    if i % 7 == 0: 
        print(i)