coupures = [50, 20, 10]
stock = [2, 5, 20]
montant = int(input("Montant a retirer : "))

reste = montant
stock_restant = stock.copy()
resultat = []

for i in range(len(coupures)):
    nombre = reste // coupures[i]
    if nombre > stock_restant[i]:
        nombre = stock_restant[i]
    resultat.append(nombre)
    stock_restant[i] -= nombre
    reste -= nombre * coupures[i]

if reste != 0:
    print("Retrait impossible")
else:
    stock = stock_restant
    for i in range(len(coupures)):
        if resultat[i] > 0:
            print(f"{resultat[i]} x {coupures[i]} EUR")
