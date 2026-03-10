age = 20
a_permis = True
a_voiture = False

if age >= 18 and a_permis and a_voiture:
    print("Vous pouvez conduire votre voiture !")
elif age >= 18 and a_permis:
    print("Vous pouvez conduire, mais vous n'avez pas de voiture")
elif age >= 18:
    print("Vous êtes majeur mais n'avez pas le permis")
else:
    print("Vous êtes trop jeune pour conduire")