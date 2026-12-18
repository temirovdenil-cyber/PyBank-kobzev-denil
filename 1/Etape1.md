1. Une banque a besoin du nom et du prénom (str), d'un solde (float), d'un code PIN (str) et d'un état de blocage (bool). On peut aussi ajouter un identifiant client (int), une adresse (str) et une date de naissance (str ou un type date si on va plus loin).

2. Je choisis float parce qu'un solde peut contenir des centimes. Mais 0.1 + 0.2 donne souvent 0.30000000000000004 en Python : les nombres flottants ne représentent pas toujours exactement les décimales. Pour une vraie application bancaire, il vaut mieux stocker les centimes en entiers ou utiliser Decimal.

3. Le PIN doit être une chaîne. Si on convertit "0420" avec int(), on obtient 420 et le zéro du début disparaît. En plus, un PIN n'est pas un nombre sur lequel on fait des calculs.

4. input() renvoie toujours une chaîne (str). "100" + 50 provoque une erreur car on mélange une chaîne et un entier. "100" * 3 donne "100100100" car la chaîne est répétée trois fois.