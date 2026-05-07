szoveg = input("Adj meg egy szöveget: ").lower()

maganhangzok = ["a", "e", "i", "o", "u"]

for betu in maganhangzok:
    helyek = [] 

    for index, karakter in enumerate(szoveg):
        if karakter == betu:
            helyek.append(index + 1) 
    
    if helyek:
        print(f"A '{betu}' magánhangzó előfordul {len(helyek)} alkalommal, a következő helyeken: {helyek}")
    else:
        print(f"A '{betu}' magánhangzó nem szerepel a szövegben.")