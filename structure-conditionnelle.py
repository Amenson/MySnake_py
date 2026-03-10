note = 85

if note >= 90:
    mention = "Excellent"
    felicitations = "Bravo ! Résultat exceptionnel !"
elif note >= 80:
    mention = "Très bien"
    felicitations = "Très bon travail !"
elif note >= 70:
    mention = "Bien"
    felicitations = "Bon résultat, continuez !"
elif note >= 60:
    mention = "Assez bien"
    felicitations = "C'est correct, vous pouvez mieux faire"
else:
    mention = "Insuffisant"
    felicitations = "Il faut travailler davantage"

print(f"Note: {note}/100")
print(f"Mention: {mention}")
print(f"Commentaire: {felicitations}")