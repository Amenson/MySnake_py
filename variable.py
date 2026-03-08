# Création de variables avec différents types
nom = "Alice"
prenom = "Marie"
age = 25
taille = 1.68
est_etudiant = True
nombre_enfants = 0

# Affichage des variables
print("=== INFORMATIONS PERSONNELLES ===")
print("Nom complet:", prenom, nom)
print("Âge:", age, "ans")
print("Taille:", taille, "mètres")
print("Est étudiant:", est_etudiant)
print("Nombre d'enfants:", nombre_enfants)

print("\n=== TYPES DE VARIABLES ===")
# Vérification des types
print("Type de nom:", type(nom))
print("Type d'âge:", type(age))
print("Type de taille:", type(taille))
print("Type d'est_etudiant:", type(est_etudiant))

print("\n=== MODIFICATION DE VARIABLES ===")
# Modification d'une variable
print("Âge avant anniversaire:", age)
age = age + 1  # ou age += 1
print("Âge après anniversaire:", age)

# Changement de statut
est_etudiant = False
print("Nouveau statut étudiant:", est_etudiant)

print("\n=== VARIABLES MULTIPLES ===")
# Création de plusieurs variables en une fois
x, y, z = 10, 20, 30
print(f"x = {x}, y = {y}, z = {z}")

# Même valeur pour plusieurs variables
a = b = c = 100
print(f"a = {a}, b = {b}, c = {c}")

print("\n=== CONVERSION DE TYPES ===")
# Conversion de types
age_texte = str(age)
print("Âge en texte:", age_texte)
print("Type de age_texte:", type(age_texte))

# Conversion d'un texte en nombre
prix_texte = "19.99"
prix = float(prix_texte)
print("Prix:", prix)
print("Prix doublé:", prix * 2)