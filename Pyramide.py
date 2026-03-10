print("Pyramide d'étoiles :")
hauteur = 6

for ligne in range(1, hauteur + 1):
    # Espaces pour centrer
    for espace in range(hauteur - ligne):
        print(" ", end="")
    
    # Étoiles
    for etoile in range(ligne):
        print("* ", end="")
    
    print()  # Nouvelle ligne