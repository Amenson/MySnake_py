import random
import string


def generer_mot_de_passe(longueur=12):
    """Génère un mot de passe sécurisé"""

    # Caractères disponibles
    minuscules = string.ascii_lowercase
    majuscules = string.ascii_uppercase
    chiffres = string.digits
    symboles = "!@#$%^&*"

    # Assurer au moins un caractère de chaque type
    mot_de_passe = [
        random.choice(minuscules),
        random.choice(majuscules),
        random.choice(chiffres),
        random.choice(symboles)
    ]

    # Compléter avec des caractères aléatoires
    tous_caracteres = minuscules + majuscules + chiffres + symboles

    for _ in range(longueur - 4):
        mot_de_passe.append(random.choice(tous_caracteres))

    # Mélanger les caractères
    random.shuffle(mot_de_passe)

    return ''.join(mot_de_passe)


print("🔐 Générateur de mots de passe")

while True:
    try:
        longueur = int(input("\nLongueur souhaitée (8-50, 0 pour quitter) : "))

        if longueur == 0:
            print("Au revoir !")
            break
        elif longueur < 8:
            print("❌ Minimum 8 caractères pour la sécurité")
            continue
        elif longueur > 50:
            print("❌ Maximum 50 caractères")
            continue

        mot_de_passe = generer_mot_de_passe(longueur)
        print(f"✅ Mot de passe généré : {mot_de_passe}")

        # Analyse de la force
        force = 0
        if any(c.islower() for c in mot_de_passe):
            force += 1
        if any(c.isupper() for c in mot_de_passe):
            force += 1
        if any(c.isdigit() for c in mot_de_passe):
            force += 1
        if any(c in "!@#$%^&*" for c in mot_de_passe):
            force += 1

        if force == 4 and longueur >= 12:
            print("🛡️ Force : Très forte")
        elif force >= 3 and longueur >= 8:
            print("🔒 Force : Forte")
        else:
            print("⚠️ Force : Moyenne")

    except ValueError:
        print("❌ Veuillez entrer un nombre valide")