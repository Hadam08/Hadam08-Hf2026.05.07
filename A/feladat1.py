import random as r

veletlen_szamok = [r.randint(1, 10) for _ in range(5)]

osszeg = sum(veletlen_szamok)

paros_szamok = [szam for szam in veletlen_szamok if szam % 2 == 0]
osszeg_paros = sum(paros_szamok)

print("Generált számok:", veletlen_szamok)
print("Az összes szám összege:", osszeg)
print("Páros számok:", paros_szamok)
print("A páros számok összege:", osszeg_paros)