historique = [200, -50, -100, 300, -20]

for i in range(len(historique)):
    print(f"{i + 1}. {historique[i]:+} EUR")

total = 0
for operation in historique:
    total += operation
print(f"Total : {total:+} EUR")

plus_gros_depot = None
plus_gros_retrait = None
retraits = []

for operation in historique:
    if operation > 0:
        if plus_gros_depot is None or operation > plus_gros_depot:
            plus_gros_depot = operation
    else:
        montant = -operation
        retraits.append(montant)
        if plus_gros_retrait is None or montant > plus_gros_retrait:
            plus_gros_retrait = montant

print(f"Plus gros depot : {plus_gros_depot if plus_gros_depot is not None else 'aucun'}")
print(f"Plus gros retrait : {plus_gros_retrait if plus_gros_retrait is not None else 'aucun'}")
print(f"Nombre de retraits : {len(retraits)}")

if retraits:
    total_retrait = 0
    for montant in retraits:
        total_retrait += montant
    print(f"Moyenne des retraits : {total_retrait / len(retraits):.2f} EUR")
else:
    print("Moyenne des retraits : aucune")
