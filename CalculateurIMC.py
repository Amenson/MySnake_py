poids = 70  # kg
taille = 1.75  # mètres

imc = poids / (taille ** 2)

print(f"Votre IMC est de {imc:.1f}")

if imc < 18.5:
    categorie = "Insuffisance pondérale"
    conseil = "Consultez un médecin pour prendre du poids sainement"
elif imc < 25:
    categorie = "Poids normal"
    conseil = "Continuez ainsi, votre poids est idéal !"
elif imc < 30:
    categorie = "Surpoids"
    conseil = "Une alimentation équilibrée et du sport vous aideront"
else:
    categorie = "Obésité"
    conseil = "Consultez un professionnel de santé"

print(f"Catégorie: {categorie}")
print(f"Conseil: {conseil}")