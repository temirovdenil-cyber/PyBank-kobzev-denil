CODE_PIN = "1234"
solde = 350
historique = []
essais = 0
code_ok = False
while essais < 3 and not code_ok:
    saisie = input("Code PIN : ")
    essais += 1
    if saisie == CODE_PIN:
        code_ok = True
    else:
        restant = 3 - essais
    if restant > 0:
     print(f"Code incorrect. {restant} essais restants.")
if code_ok:
 print("Bienvenue")
choix = ""
while choix != "0":
    print("\n1. Solde   2. Dépôt   3. Retrait   0. Quitter")
    choix = input("Choix : ")
    if choix == "1":
         print(f"Solde : {solde:.2f} €")
    elif choix == "2" or choix == "3":
     saisie = input("Montant : ")
while not saisie.isdigit(): print("Saisis un nombre entier positif.")
saisie = input("Montant : ")
montant = int(saisie)
if choix == "2":       
   if montant <= 0:
    print("Erreur : montant invalide")



