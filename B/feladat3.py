import random as r

oszlopok = ["A", "B", "C"]
sorok = ["1", "2", "3"]

hajo_oszlop = r.choice(oszlopok)
hajo_sor = r.choice(sorok)
hajo_pozicio = hajo_oszlop + hajo_sor

print("Üdv a Torpedó játékban!")
print("A játéktér 3x3-as, oszlopok: A, B, C; sorok: 1, 2, 3")
print("Próbáld eltalálni a hajó pozícióját!")

probalkozasok = 0

while True:
    tipp = input("Add meg a tippet (pl. B2): ").upper()
    probalkozasok += 1

    if len(tipp) != 2 or tipp[0] not in oszlopok or tipp[1] not in sorok:
        print("Érvénytelen tipp! Használd az A-C oszlopokat és 1-3 sorokat.")
        continue
    
    if tipp == hajo_pozicio:
        print(f"Talált! A hajó a(z) {hajo_pozicio} pozíción volt.")
        print(f"Sikerült {probalkozasok} próbálkozásból eltalálni a hajót.")
        break
    else:
        print("Nem talált! Próbáld újra.")