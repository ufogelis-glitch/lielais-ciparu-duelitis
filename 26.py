"""
Autors: Uldis Fogelis
Datums: 02.12.2026
Spēles mērķis: Aprēķināt varoņa
duelī iegūtos punktus.
"""
vards = input("Ievadi varona vardu: ")
speks = int(input("Uzbrukuma speks: "))
veiksme = float(input("Veiksmes koeficients: "))
rezultats = (speks ** 2) * veiksme + speks % 3
print(f"{vards} duelī iegūst {rezultats:.1f} punktus!")
