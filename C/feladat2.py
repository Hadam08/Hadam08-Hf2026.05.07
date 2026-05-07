szavak = ["Alma", "eper", "Ananász", "körte", "eperfa", "barack", "eperkoma"]

a_kezdett = [szo for szo in szavak if szo.lower().startswith('a')]

e_tartalmaz = [szo for szo in szavak if 'e' in szo.lower()]

print(f"'A' vagy 'a' betűvel kezdődő szavak ({len(a_kezdett)} db): {a_kezdett}")
print(f"'E' vagy 'e' betűt tartalmazó szavak ({len(e_tartalmaz)} db): {e_tartalmaz}")