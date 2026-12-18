nom = "Kobzev"
prenom = "Denil"
solde = 350.00
code_pin = "0420"
est_bloque = False
print(f"Client:{prenom} {nom}")
print(f"Solde:{solde:.2f} €")
print("Type du nom:", type(nom))
print("Type du prénom:", type(prenom))
print("Type du solde:", type(solde))
print("Type du PIN:", type(code_pin))
print("Type du blocage:", type(est_bloque))
montant = input("Montant à ajouter: ")
solde = solde + float(montant)
print(f"Nouveau solde : {solde:.2f} €")
