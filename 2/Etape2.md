1
Pour un retrait, je teste dans cet ordre : montant positif, multiple de 10, montant inférieur ou égal au solde après plafond de 500 €. Chaque cas refusé affiche son propre message. Il y a quatre cas d'erreur. L'ordre peut changer le message : avec un solde de 350 €, un retrait de 600 € est à la fois supérieur au solde et au plafond. Si je teste le solde avant le plafond, le programme affiche « solde insuffisant » ; si je teste le plafond avant le solde, il affiche « plafond dépassé ».
2
On utilise le reste de la division : montant % 10 == 0. Si le reste vaut zéro, c'est un multiple de 10.
3 
affecte une valeur à une variable, alors que == compare deux valeurs. and demande que les deux conditions soient vraies ; or demande qu'au moins une soit vraie. La condition complète est : montant > 0 and montant % 10 == 0 and montant <= solde and montant <= 500.
4
not (montant > 0 and montant <= 500) devient montant <= 0 or montant > 500.