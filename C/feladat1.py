import random as r

veletlen_szamok = [r.randint(1, 10) for _ in range(5)]

paros_db = sum(1 for szam in veletlen_szamok if szam % 2 == 0)

print("Generált számok:", veletlen_szamok)
print("A páros számok száma:", paros_db)