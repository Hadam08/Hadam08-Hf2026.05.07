import random as r

szavak = ["alma", "banán", "eper", "narancs", "körte"]

szo = r.choice(szavak)


print("A kiválasztott szó betűi:")
for betu in szo:
    print(betu)
print("\nMost kezdődhet a játék!")


jo_tippek = []
rossz_tippek = []

while True:
    tipp = input("Adj meg egy betűt (vagy ENTER a kilépéshez): ").lower()
    

    if tipp == "":
        print("Kilépés a játékból.")
        break
    

    if len(tipp) != 1 or not tipp.isalpha():
        print("Kérlek, csak egy betűt adj meg!")
        continue
    
    if tipp in jo_tippek or tipp in rossz_tippek:
        print("Ezt a betűt már próbáltad.")
        continue
    
  
    if tipp in szo:
        print(f"Igen! A(z) '{tipp}' betű szerepel a szóban.")
        jo_tippek.append(tipp)
    else:
        print(f"Nem. A(z) '{tipp}' betű nem szerepel a szóban.")
        rossz_tippek.append(tipp)
    
   
    kiirando = ""
    for betu in szo:
        if betu in jo_tippek:
            kiirando += betu
        else:
            kiirando += "_"
    print("Jelenlegi állás:", kiirando)
    

    print("Jó tippek:", jo_tippek)
    print("Rossz tippek:", rossz_tippek)
    print("-" * 30)

print(f"A szó: {szo}")