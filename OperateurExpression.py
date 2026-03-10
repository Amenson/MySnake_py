# Démonstration des opérateurs Python

print("=== OPÉRATEURS ARITHMÉTIQUES ===")
a = 15
b = 4

print(f"a = {a}, b = {b}")
print(f"Addition: {a} + {b} = {a + b}")
print(f"Soustraction: {a} - {b} = {a - b}")
print(f"Multiplication: {a} * {b} = {a * b}")
print(f"Division: {a} / {b} = {a / b}")
print(f"Division entière: {a} // {b} = {a // b}")
print(f"Modulo: {a} % {b} = {a % b}")
print(f"Puissance: {a} ** {b} = {a ** b}")

print("\n=== ORDRE DE PRIORITÉ ===")
resultat1 = 2 + 3 * 4
resultat2 = (2 + 3) * 4
print(f"2 + 3 * 4 = {resultat1}")
print(f"(2 + 3) * 4 = {resultat2}")

print("\n=== OPÉRATEURS DE COMPARAISON ===")
x = 10
y = 20

print(f"x = {x}, y = {y}")
print(f"x == y: {x == y}")
print(f"x != y: {x != y}")
print(f"x < y: {x < y}")
print(f"x > y: {x > y}")
print(f"x <= y: {x <= y}")
print(f"x >= y: {x >= y}")

print("\n=== OPÉRATEURS LOGIQUES ===")
age = 20
a_permis = True
est_weekend = False

print(f"Âge: {age}, A le permis: {a_permis}, Weekend: {est_weekend}")
print(f"Peut conduire (âge >= 18 ET a le permis): {age >= 18 and a_permis}")
print(f"Peut sortir tard (weekend OU âge >= 18): {est_weekend or age >= 18}")
print(f"Doit travailler (PAS weekend): {not est_weekend}")

print("\n=== OPÉRATEURS D'ASSIGNATION ===")
score = 100
print(f"Score initial: {score}")

score += 25  # score = score + 25
print(f"Après +25: {score}")

score *= 2   # score = score * 2
print(f"Après *2: {score}")

score //= 3  # score = score // 3
print(f"Après //3: {score}")

print("\n=== OPÉRATEURS D'APPARTENANCE ===")
phrase = "Python est fantastique"
mot_recherche = "Python"

print(f"Phrase: '{phrase}'")
print(f"'{mot_recherche}' dans la phrase: {mot_recherche in phrase}")
print(f"'Java' dans la phrase: {'Java' in phrase}")

# Exemple pratique : validation d'email
email = "alice@example.com"
email_valide = "@" in email and "." in email
print(f"\nEmail '{email}' est valide: {email_valide}")

print("\n=== EXEMPLE COMPLEXE ===")
# Calcul de remise avec conditions multiples
prix_original = 100
age_client = 67
est_membre = True

# Remises
remise_age = 15 if age_client >= 65 else 0
remise_membre = 10 if est_membre else 0
remise_totale = remise_age + remise_membre

prix_final = prix_original * (1 - remise_totale / 100)

print(f"Prix original: {prix_original}CFA")
print(f"Âge client: {age_client} ans")
print(f"Membre: {est_membre}")
print(f"Remise âge: {remise_age}%")
print(f"Remise membre: {remise_membre}%")
print(f"Remise totale: {remise_totale}%")
print(f"Prix final: {prix_final}CFA")