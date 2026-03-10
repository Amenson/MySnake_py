# Démonstration complète des structures conditionnelles

print("=== EXEMPLE 1: VÉRIFICATION D'ÂGE ===")
age = 20

if age >= 18:
    print(f"✅ Vous avez {age} ans, vous êtes majeur !")
    print("Vous pouvez voter et conduire")
else:
    print(f"❌ Vous avez {age} ans, vous êtes mineur")
    print(f"Plus que {18 - age} années avant la majorité")

print("\n=== EXEMPLE 2: SYSTÈME DE NOTES ===")
note = 85

if note >= 90:
    mention = "Excellent"
    emoji = "🏆"
elif note >= 80:
    mention = "Très bien"
    emoji = "🥇"
elif note >= 70:
    mention = "Bien"
    emoji = "👍"
elif note >= 60:
    mention = "Assez bien"
    emoji = "👌"
else:
    mention = "Insuffisant"
    emoji = "📚"

print(f"Note: {note}/100")
print(f"Mention: {mention} {emoji}")

print("\n=== EXEMPLE 3: CONDITIONS MULTIPLES ===")
age = 25
a_permis = True
a_voiture = True
argent = 100

print(f"Âge: {age}, Permis: {a_permis}, Voiture: {a_voiture}, Argent: {argent}€")

if age >= 18 and a_permis and a_voiture:
    print("🚗 Vous pouvez conduire votre propre voiture !")
elif age >= 18 and a_permis and argent >= 50:
    print("🚕 Vous pouvez louer une voiture !")
elif age >= 18 and a_permis:
    print("🚌 Vous pouvez prendre les transports en commun")
elif age >= 18:
    print("📖 Vous devriez passer le permis de conduire")
else:
    print("⏰ Vous êtes trop jeune pour conduire")

print("\n=== EXEMPLE 4: CALCULATEUR DE REMISE ===")
prix_original = 120
age_client = 67
est_membre = True
jour_semaine = "mardi"

print(f"Prix original: {prix_original}€")
print(f"Client: {age_client} ans, Membre: {est_membre}, Jour: {jour_semaine}")

remise_totale = 0

# Vérification des différentes remises
if age_client >= 65:
    remise_totale += 15
    print("✅ Remise senior (65+): 15%")

if est_membre:
    remise_totale += 10
    print("✅ Remise membre: 10%")

if jour_semaine in ["mardi", "mercredi"]:
    remise_totale += 5
    print(f"✅ Remise jour spécial ({jour_semaine}): 5%")

if prix_original >= 100:
    remise_totale += 5
    print("✅ Remise gros achat (100€+): 5%")

# Calcul du prix final
if remise_totale > 0:
    prix_final = prix_original * (1 - remise_totale / 100)
    economie = prix_original - prix_final
    print(f"\n💰 Remise totale: {remise_totale}%")
    print(f"💳 Prix final: {prix_final:.2f}€")
    print(f"🎉 Vous économisez: {economie:.2f}€")
else:
    print("\n❌ Aucune remise applicable")
    print(f"💳 Prix à payer: {prix_original}€")

print("\n=== EXEMPLE 5: OPÉRATEUR TERNAIRE ===")
temperature = 22
meteo = "ensoleillé"

# Version normale
if temperature > 20 and meteo == "ensoleillé":
    activite = "pique-nique"
else:
    activite = "cinéma"

# Version ternaire (plus courte)
activite_courte = "pique-nique" if temperature > 20 and meteo == "ensoleillé" else "cinéma"

print(f"Température: {temperature}°C, Météo: {meteo}")
print(f"Activité recommandée: {activite}")
print(f"Version courte: {activite_courte}")

print("\n=== EXEMPLE 6: VALIDATION DE DONNÉES ===")
nom = "Alice"
email = "alice@example.com"
mot_de_passe = "MonMotDePasse123"

print("=== VALIDATION DU PROFIL ===")

# Validation du nom
if nom and len(nom) >= 2:
    print("✅ Nom valide")
else:
    print("❌ Nom invalide (trop court ou vide)")

# Validation de l'email
if email and "@" in email and "." in email:
    print("✅ Email valide")
else:
    print("❌ Email invalide")

# Validation du mot de passe
mot_de_passe_valide = (
    len(mot_de_passe) >= 8 and
    any(c.isupper() for c in mot_de_passe) and
    any(c.islower() for c in mot_de_passe) and
    any(c.isdigit() for c in mot_de_passe)
)

if mot_de_passe_valide:
    print("✅ Mot de passe sécurisé")
else:
    print("❌ Mot de passe trop faible")
    print("   (Minimum 8 caractères, majuscule, minuscule, chiffre)")

# Résultat final
if nom and email and "@" in email and mot_de_passe_valide:
    print("\n🎉 Profil complet et valide !")
else:
    print("\n⚠️ Veuillez corriger les erreurs ci-dessus")