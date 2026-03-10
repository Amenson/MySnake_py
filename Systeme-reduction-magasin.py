prix_total = 150
age_client = 67
est_membre = True
jour = "mardi"

reduction = 0

# Réduction senior
if age_client >= 65:
    reduction += 15
    print("Réduction senior: 15%")

# Réduction membre
if est_membre:
    reduction += 10
    print("Réduction membre: 10%")

# Réduction jour spécial
if jour == "mardi":
    reduction += 5
    print("Réduction mardi: 5%")

# Réduction gros achat
if prix_total >= 100:
    reduction += 5
    print("Réduction gros achat: 5%")

# Calcul du prix final
prix_final = prix_total * (1 - reduction / 100)

print(f"\nPrix original: {prix_total}€")
print(f"Réduction totale: {reduction}%")
print(f"Prix final: {prix_final:.2f}€")
print(f"Économies: {prix_total - prix_final:.2f}€")