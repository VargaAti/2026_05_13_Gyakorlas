import statistics
class Pilota:
    def __init__(self, nev, csapat, nemzet, rajtsz, osszpont):
        self.nev = nev
        self.csapat = csapat
        self.nemzet = nemzet
        self.rajtsz = rajtsz
        self.osszpont = int(osszpont)


pilotak = []
with open('motogp\pilotak.txt', 'r', encoding='utf-8') as forrasfajl:
    next(forrasfajl)
    for sor in forrasfajl:
        adatok = sor.strip().split(';')
        pilota = Pilota(adatok[0], adatok[1], adatok[2], adatok[3], adatok[4])
        pilotak.append(pilota)

#3.2
print(f"3.2 feladat: Az állományban {len(pilotak)} pilóta szerepl")

3.3
max_pont_pil = (max(pilotak, key= lambda pilota: pilota.osszpont))
print(f"3.3 feladat: Név {max_pont_pil.nev}")
print(f"Csapat: {max_pont_pil.csapat}")
print(f"Nemzetiség: {max_pont_pil.nemzet}")
print(f"Rajtszám: {max_pont_pil.rajtsz}")
print(f"Pontszám: {max_pont_pil.osszpont}")

#3.3 favágó
# max_pontos = pilotak[0]
# for pilota in pilotak:
#     if pilota.osszpont > max_pontos.osszpont:
#         max_pontos = pilotak[pilota]
# print(f"Név {max_pontos.nev}")
# print(f"Csapat: {max_pontos.csapat}")
# print(f"Nemzetiség: {max_pontos.nemzet}")
# print(f"Rajtszám: {max_pontos.rajtsz}")
# print(f"Pontszám: {max_pontos.osszpont}")

#3.4
in_nev = input("3.4 feladat: Írjon be egy csapatnevet: ")
for pilota in pilotak:
    if pilota.csapat == in_nev:
        print(pilota.nev)
    
#3.5
spanyol_pi = []
for pilota in pilotak:
    if pilota.nemzet == "spanyol":
        spanyol_pi.append(pilota.osszpont)
        
if spanyol_pi == []:
    print("Nincs spanyol pilóta.")
print(f"3.5 feladat: A spanyol pilótál átlagos pontszáma {statistics.mean(spanyol_pi)} pont.")