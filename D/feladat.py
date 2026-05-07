szamok = []

print("Adj meg számokat! A bekérés akkor fejeződik be, ha üresen ENTER-t ütsz vagy 'X'-et írsz.")

while True:
    ertek = input("Szám: ").strip()  
    
    if ertek == "" or ertek.lower() == "x": 
        break
    
    try:
        szam = int(ertek)
        szamok.append(szam)
    except ValueError:
        print("Érvénytelen érték! Kérlek, számot adj meg.")

print("\nA megadott számok:", szamok)

parosok = [sz for sz in szamok if sz % 2 == 0]

if parosok:
    legkisebb_paros = min(parosok)
    legnagyobb_paros = max(parosok)
    print(f"A legkisebb páros szám: {legkisebb_paros}")
    print(f"A legnagyobb páros szám: {legnagyobb_paros}")
else:
    print("Nincs páros szám a listában.")