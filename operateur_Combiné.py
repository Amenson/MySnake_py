# Calcul d'une remise
prix_original = 100
pourcentage_remise = 20
age_client = 65

# Remise senior (10% supplémentaire si âge >= 65)
remise_senior = 10 if age_client >= 65 else 0
remise_totale = pourcentage_remise + remise_senior

prix_final = prix_original * (1 - remise_totale / 100)
print(f"Prix final : {prix_final}€")  # Prix final : 70.0€