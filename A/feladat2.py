szamok = []

print("Adj meg egész számokat [-5;5] intervallumban.")
print("A program leáll, ha kívül eső számot adsz meg.")

while True:
    try:
        ertek = int(input("Szám: "))
    except ValueError:
        print("Kérlek, egész számot adj meg!")
        continue

    if ertek < -5 or ertek > 5:
        print("A szám kívül esik az intervallumon, a bekérés véget ért.")
        break

    szamok.append(ertek)

osszeg = sum(szamok)

print("Megadott számok:", szamok)
print("A számok összege:", osszeg)