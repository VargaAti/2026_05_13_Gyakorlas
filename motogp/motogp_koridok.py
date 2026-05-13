import random as rn
def gyors_kor(korido):
    if korido < 105:
        return True
    else:
        return False
    
korok = []
for i in range(119):
    if gyors_kor(rn.randint(95, 120)):
        korok.append(i)

print(f"A 120 körből {len(korok)} bolt 105 másodpercnél gyorsabb.")
print(f"Ez az összes kör {round(len(korok) / 120 * 100, 2)}%-a.")