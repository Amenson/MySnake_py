print("Nombres pairs de 1 à 10 :")
for i in range(1, 11):
    if i % 2 != 0:  # Si le nombre est impair
        continue  # Passe à l'itération suivante
    print(i)  # Ne s'exécute que pour les nombres pairs