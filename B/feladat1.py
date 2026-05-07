import random as r


szamok = [r.randint(1, 7) for _ in range(5)]

felhasznalo_szam = int(input("Adj meg egy számot 1 és 7 között: "))

if felhasznalo_szam in szamok:
    print(f"A {felhasznalo_szam} szerepel a listában!")
else:
    print(f"A {felhasznalo_szam} nem szerepel a listában.")

print("A lista elemei:", szamok)