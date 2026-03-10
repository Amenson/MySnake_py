print("Calculateur de moyenne")
print("Entrez vos notes (tapez 'fin' pour terminer) :")

notes = [20, 18, 15, 12, 8]  # Exemple de notes pré-remplies
total = 0
compteur = 0

while True:
    entree = input(f"Note {compteur + 1} : ")
    
    if entree.lower() == 'fin':
        break
    
    try:
        note = float(entree)
        if 0 <= note <= 20:
            notes.append(note)
            total += note
            compteur += 1
            print(f"✅ Note {note} ajoutée")
        else:
            print("❌ La note doit être entre 0 et 20")
    except ValueError:
        print("❌ Veuillez entrer un nombre valide")

if compteur > 0:
    moyenne = total / compteur
    print(f"\n📊 Résultats :")
    print(f"Nombre de notes : {compteur}")
    print(f"Notes : {notes}")
    print(f"Moyenne : {moyenne:.2f}/20")
    
    if moyenne >= 16:
        mention = "Très bien"
    elif moyenne >= 14:
        mention = "Bien"
    elif moyenne >= 12:
        mention = "Assez bien"
    elif moyenne >= 10:
        mention = "Passable"
    else:
        mention = "Insuffisant"
    
    print(f"Mention : {mention}")
else:
    print("Aucune note saisie")