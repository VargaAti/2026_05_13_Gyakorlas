korok = int(input("Körök száma: "))
atlag_fogy = float(input("Átlagos fogyasztás körönként: "))
tartaly_meret = int(input("A tartály mérete (liter): "))

szukseges = korok * atlag_fogy
print(f"A versenyhez szükséges üzemanyag: {szukseges} liter.")

uzema = tartaly_meret - szukseges
if uzema >= 0:
    print("A tartály elegendő a versenyhez.")
else:
    print(f"A tartály NEM elegendő a versenyhez. Még {abs(uzema)} liter üzemanyag szükséges.")