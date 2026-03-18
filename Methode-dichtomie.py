def dichotomie(f, a, b, epsilon=1e-6, max_iter=100):
    """
    f : fonction à étudier
    a, b : bornes de l'intervalle
    epsilon : précision souhaitée
    max_iter : nombre maximum d'itérations
    """

    # Vérification de la condition initiale
    if f(a) * f(b) >= 0:
        print("La méthode ne peut pas être appliquée sur cet intervalle.")
        return None

    for i in range(max_iter):
        c = (a + b) / 2  # milieu

        # Affichage des étapes
        print(f"Iteration {i+1}: a={a}, b={b}, c={c}, f(c)={f(c)}")

        # Condition d'arrêt
        if abs(f(c)) < epsilon or (b - a) / 2 < epsilon:
            print("\nSolution trouvée :", c)
            return c

        # Mise à jour de l'intervalle
        if f(a) * f(c) < 0:
            b = c
        else:
            a = c

    print("\nNombre maximum d'itérations atteint.")
    return (a + b) / 2


# Exemple d'utilisation
def f(x):
    return x**3 - x - 2  # racine proche de 1.521

# Appel de la fonction
racine = dichotomie(f, 1, 2)

print("\nRacine approximative :", racine)