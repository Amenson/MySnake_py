phrase = "Bonjour le monde"
voyelles = "aeiouAEIOU"
compteur_voyelles = 0

print(f"Phrase : '{phrase}'")
print("Analyse des lettres :")

for lettre in phrase:
    if lettre in voyelles:
        print(f"'{lettre}' est une voyelle")
        compteur_voyelles += 1
    elif lettre.isalpha():  # Si c'est une lettre
        print(f"'{lettre}' est une consonne")

print(f"\nTotal de voyelles : {compteur_voyelles}")