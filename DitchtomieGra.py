import numpy as np
import matplotlib.pyplot as plt

def dichotomie(f, a, b, epsilon=1e-6, max_iter=100):
    if f(a) * f(b) >= 0:
        print("Erreur : f(a) et f(b) doivent être de signes opposés.")
        return None

    points = []  # pour stocker les milieux

    for i in range(max_iter):
        c = (a + b) / 2
        points.append(c)

        if abs(f(c)) < epsilon or (b - a) / 2 < epsilon:
            return c, points

        if f(a) * f(c) < 0:
            b = c
        else:
            a = c

    return (a + b) / 2, points


# Fonction à étudier
def f(x):
    return x**3 - x - 2


# Intervalle initial
a = 1
b = 2

# Calcul de la racine
racine, points = dichotomie(f, a, b)

print("Racine approximative :", racine)


# ------------------ TRACÉ GRAPHIQUE ------------------

# Domaine pour la courbe
x = np.linspace(a - 1, b + 1, 400)
y = f(x)

plt.figure()

# Courbe de la fonction
plt.plot(x, y, label="f(x) = x^3 - x - 2")

# Axe horizontal
plt.axhline(0)

# Points de dichotomie
y_points = [f(p) for p in points]
plt.scatter(points, y_points, marker='o', label="Itérations")

# Racine trouvée
plt.scatter(racine, f(racine), marker='x', label="Racine")

# Décoration
plt.title("Méthode de Dichotomie")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.legend()
plt.grid()

plt.show()