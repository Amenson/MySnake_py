# Démonstration complète des boucles Python

print("=== BOUCLE FOR AVEC RANGE ===")
print("Comptage de 1 à 5 :")
for i in range(1, 6):
    print(f"  {i}")

print("\nNombres pairs de 0 à 10 :")
for i in range(0, 11, 2):
    print(f"  {i}", end=" ")
print()  # Nouvelle ligne

print("\nCompte à rebours :")
for i in range(5, 0, -1):
    print(f"  {i}...")
print("  🚀 Décollage !")

print("\n=== PARCOURS DE CHAÎNES ===")
mot = "Python"
print(f"Lettres du mot '{mot}' :")
for lettre in mot:
    print(f"  - {lettre}")

# Compter les voyelles
phrase = "Bonjour le monde"
voyelles = "aeiouAEIOU"
compteur_voyelles = 0

print(f"\nAnalyse de '{phrase}' :")
for lettre in phrase:
    if lettre in voyelles:
        compteur_voyelles += 1
        print(f"  '{lettre}' → voyelle")

print(f"Total voyelles : {compteur_voyelles}")

print("\n=== BOUCLE WHILE ===")
print("Compte à rebours avec while :")
compteur = 5
while compteur > 0:
    print(f"  {compteur}...")
    compteur -= 1
print("  🎉 Terminé !")

# Exemple pratique : deviner un nombre
import random
nombre_secret = random.randint(1, 10)
tentatives = 0
max_tentatives = 3

print(f"\n🎯 Devinez le nombre entre 1 et 10 (max {max_tentatives} tentatives)")
print("(Pour la démo, le nombre est", nombre_secret, ")")

while tentatives < max_tentatives:
    # Simulation d'une entrée utilisateur
    propositions = [5, 8, nombre_secret]  # Simulation
    proposition = propositions[tentatives] if tentatives < len(propositions) else nombre_secret
    
    print(f"Tentative {tentatives + 1} : {proposition}")
    tentatives += 1
    
    if proposition == nombre_secret:
        print(f"  ✅ Bravo ! Trouvé en {tentatives} tentative(s) !")
        break
    elif proposition < nombre_secret:
        print("  📈 Trop petit !")
    else:
        print("  📉 Trop grand !")
else:
    print(f"  😞 Perdu ! Le nombre était {nombre_secret}")

print("\n=== CONTRÔLE DE BOUCLE : BREAK ET CONTINUE ===")
print("Recherche du nombre 7 :")
for i in range(1, 15):
    if i == 7:
        print(f"  ✅ Trouvé {i} !")
        break
    print(f"  Vérification de {i}")
print("Recherche terminée")

print("\nAffichage des nombres pairs seulement :")
for i in range(1, 11):
    if i % 2 != 0:  # Si impair
        continue    # Passer au suivant
    print(f"  {i} est pair")

print("\n=== BOUCLE AVEC ELSE ===")
print("Recherche du nombre 15 :")
for i in range(1, 10):
    print(f"  Vérification de {i}")
    if i == 15:
        print("  ✅ Trouvé !")
        break
else:
    print("  ❌ 15 non trouvé dans la plage 1-9")

print("\n=== BOUCLES IMBRIQUÉES ===")
print("Table de multiplication (3 premières) :")
for table in range(1, 4):
    print(f"\nTable de {table} :")
    for multiplicateur in range(1, 6):
        resultat = table * multiplicateur
        print(f"  {table} × {multiplicateur} = {resultat}")

print("\n=== MOTIF D'ÉTOILES ===")
hauteur = 4
print("Pyramide d'étoiles :")
for ligne in range(1, hauteur + 1):
    # Espaces pour centrer
    espaces = " " * (hauteur - ligne)
    # Étoiles
    etoiles = "* " * ligne
    print(f"{espaces}{etoiles}")

print("\n=== EXEMPLE PRATIQUE : ANALYSE DE TEXTE ===")
texte = "Python est un langage fantastique"
print(f"Texte à analyser : '{texte}'")

# Statistiques
nb_caracteres = len(texte)
nb_mots = len(texte.split())
nb_voyelles = 0
nb_consonnes = 0
nb_espaces = 0

for caractere in texte:
    if caractere == ' ':
        nb_espaces += 1
    elif caractere.lower() in 'aeiou':
        nb_voyelles += 1
    elif caractere.isalpha():
        nb_consonnes += 1

print("\n📊 Statistiques :")
print(f"  Caractères total : {nb_caracteres}")
print(f"  Mots : {nb_mots}")
print(f"  Voyelles : {nb_voyelles}")
print(f"  Consonnes : {nb_consonnes}")
print(f"  Espaces : {nb_espaces}")

print("\n=== GÉNÉRATEUR DE SÉQUENCE ===")
print("Séquence de Fibonacci (10 premiers termes) :")
a, b = 0, 1
compteur = 0
fibonacci = []

while compteur < 10:
    fibonacci.append(a)
    a, b = b, a + b
    compteur += 1

print("Fibonacci :", fibonacci)

# Affichage formaté
print("\nAffichage formaté :")
for i, nombre in enumerate(fibonacci):
    print(f"  F({i}) = {nombre}")

print("\n=== VALIDATION D'ENTRÉE (SIMULATION) ===")
# Simulation d'une validation de mot de passe
mots_de_passe_test = ["123", "motdepasse", "MotDePasse123!"]
mot_de_passe_correct = "MotDePasse123!"

for mdp in mots_de_passe_test:
    print(f"\nTest du mot de passe : '{mdp}'")
    
    # Vérifications
    validations = []
    
    if len(mdp) >= 8:
        validations.append("✅ Longueur suffisante")
    else:
        validations.append("❌ Trop court (min 8 caractères)")
    
    if any(c.isupper() for c in mdp):
        validations.append("✅ Contient une majuscule")
    else:
        validations.append("❌ Pas de majuscule")
    
    if any(c.islower() for c in mdp):
        validations.append("✅ Contient une minuscule")
    else:
        validations.append("❌ Pas de minuscule")
    
    if any(c.isdigit() for c in mdp):
        validations.append("✅ Contient un chiffre")
    else:
        validations.append("❌ Pas de chiffre")
    
    if any(c in "!@#$%^&*" for c in mdp):
        validations.append("✅ Contient un symbole")
    else:
        validations.append("❌ Pas de symbole")
    
    for validation in validations:
        print(f"  {validation}")
    
    # Résultat final
    if all("✅" in v for v in validations):
        print("  🎉 Mot de passe valide !")
    else:
        print("  ⚠️ Mot de passe à améliorer")

print("\n🎯 Démonstration terminée ! Les boucles sont un outil puissant pour automatiser les tâches répétitives.")