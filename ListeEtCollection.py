# Démonstration complète des listes Python

print("=== CRÉATION ET ACCÈS AUX LISTES ===")
# Différents types de listes
fruits = ["pomme", "banane", "orange", "kiwi"]
nombres = [1, 2, 3, 4, 5]
mixte = ["Alice", 25, True, 3.14, "Python"]

print(f"Fruits : {fruits}")
print(f"Nombres : {nombres}")
print(f"Mixte : {mixte}")

# Accès aux éléments
print(f"\nPremier fruit : {fruits[0]}")
print(f"Dernier fruit : {fruits[-1]}")
print(f"Deuxième nombre : {nombres[1]}")

print("\n=== SLICING (DÉCOUPAGE) ===")
alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j']
print(f"Alphabet : {alphabet}")
print(f"Premiers 3 : {alphabet[:3]}")
print(f"Derniers 3 : {alphabet[-3:]}")
print(f"Du milieu : {alphabet[3:7]}")
print(f"Un sur deux : {alphabet[::2]}")
print(f"Inversé : {alphabet[::-1]}")

print("\n=== MODIFICATION DES LISTES ===")
ma_liste = ["a", "b", "c", "d"]
print(f"Liste originale : {ma_liste}")

# Modifier un élément
ma_liste[1] = "B"
print(f"Après modification : {ma_liste}")

# Modifier plusieurs éléments
ma_liste[2:4] = ["C", "D", "E"]
print(f"Après modification multiple : {ma_liste}")

print("\n=== MÉTHODES D'AJOUT ===")
courses = ["lait", "pain"]
print(f"Liste initiale : {courses}")

# append() - ajoute un élément
courses.append("œufs")
print(f"Après append : {courses}")

# insert() - insère à une position
courses.insert(1, "beurre")
print(f"Après insert : {courses}")

# extend() - ajoute plusieurs éléments
nouveaux_items = ["fromage", "yaourt"]
courses.extend(nouveaux_items)
print(f"Après extend : {courses}")

print("\n=== MÉTHODES DE SUPPRESSION ===")
animaux = ["chat", "chien", "oiseau", "chat", "poisson"]
print(f"Liste originale : {animaux}")

# remove() - supprime la première occurrence
animaux.remove("chat")
print(f"Après remove('chat') : {animaux}")

# pop() - supprime et retourne un élément
animal_supprime = animaux.pop()
print(f"Animal supprimé : {animal_supprime}")
print(f"Liste après pop : {animaux}")

# pop() avec index
premier_animal = animaux.pop(0)
print(f"Premier animal supprimé : {premier_animal}")
print(f"Liste finale : {animaux}")

print("\n=== RECHERCHE ET COMPTAGE ===")
notes = [15, 18, 12, 15, 16, 15, 14, 18]
print(f"Notes : {notes}")

# count() - compte les occurrences
nb_15 = notes.count(15)
print(f"Nombre de fois où 15 apparaît : {nb_15}")

# index() - trouve l'index
index_18 = notes.index(18)
print(f"Premier index de 18 : {index_18}")

# in / not in - vérifier la présence
if 20 in notes:
    print("Il y a une note de 20")
else:
    print("Pas de note de 20")

print("\n=== TRI ET ORGANISATION ===")
nombres_desordre = [3, 1, 4, 1, 5, 9, 2, 6, 5]
print(f"Nombres désordonnés : {nombres_desordre}")

# sort() - trie sur place
nombres_desordre.sort()
print(f"Après sort() : {nombres_desordre}")

# sorted() - retourne une nouvelle liste triée
mots = ["python", "est", "fantastique", "et", "puissant"]
mots_tries = sorted(mots)
print(f"Mots originaux : {mots}")
print(f"Mots triés : {mots_tries}")

# reverse() - inverse l'ordre
mots.reverse()
print(f"Mots inversés : {mots}")

print("\n=== PARCOURS DE LISTES ===")
couleurs = ["rouge", "vert", "bleu", "jaune"]

print("Parcours simple :")
for couleur in couleurs:
    print(f"  - {couleur}")

print("\nParcours avec enumerate :")
for index, couleur in enumerate(couleurs, 1):
    print(f"  {index}. {couleur}")

print("\n=== LIST COMPREHENSIONS ===")
# Carrés des nombres de 0 à 9
carres = [x ** 2 for x in range(10)]
print(f"Carrés : {carres}")

# Nombres pairs seulement
pairs = [x for x in range(20) if x % 2 == 0]
print(f"Nombres pairs : {pairs}")

# Transformation de chaînes
mots = ["python", "java", "javascript", "go"]
mots_majuscules = [mot.upper() for mot in mots if len(mot) > 4]
print(f"Mots longs en majuscules : {mots_majuscules}")

# Avec condition ternaire
nombres = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
resultat = ["pair" if x % 2 == 0 else "impair" for x in nombres]
print(f"Parité : {resultat}")

print("\n=== LISTES IMBRIQUÉES (MATRICES) ===")
# Création d'une matrice 3x3
matrice = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("Matrice 3x3 :")
for ligne in matrice:
    print(f"  {ligne}")

print(f"\nÉlément [1][2] : {matrice[1][2]}")

# Parcours avec indices
print("\nParcours avec indices :")
for i, ligne in enumerate(matrice):
    for j, element in enumerate(ligne):
        print(f"  [{i}][{j}] = {element}")

print("\n=== EXEMPLE PRATIQUE : GESTIONNAIRE DE TÂCHES ===")


class GestionnaireTaches:
    def __init__(self):
        self.taches = []

    def ajouter_tache(self, tache, priorite="normale"):
        nouvelle_tache = {
            "description": tache,
            "priorite": priorite,
            "terminee": False
        }
        self.taches.append(nouvelle_tache)
        print(f"✅ Tâche ajoutée : {tache}")

    def terminer_tache(self, index):
        if 0 <= index < len(self.taches):
            self.taches[index]["terminee"] = True
            print(f"✅ Tâche terminée : {self.taches[index]['description']}")
        else:
            print("❌ Index de tâche invalide")

    def afficher_taches(self):
        if not self.taches:
            print("📝 Aucune tâche")
            return

        print("\n📋 LISTE DES TÂCHES :")
        for i, tache in enumerate(self.taches):
            statut = "✅" if tache["terminee"] else "⏳"
            priorite = tache["priorite"].upper()
            print(f"  {i + 1}. {statut} [{priorite}] {tache['description']}")

    def taches_par_priorite(self):
        # Trier par priorité (haute > normale > basse)
        ordre_priorite = {"haute": 3, "normale": 2, "basse": 1}
        taches_triees = sorted(
            self.taches,
            key=lambda t: ordre_priorite.get(t["priorite"], 0),
            reverse=True
        )

        print("\n🎯 TÂCHES PAR PRIORITÉ :")
        for tache in taches_triees:
            if not tache["terminee"]:
                print(f"  [{tache['priorite'].upper()}] {tache['description']}")


# Démonstration du gestionnaire
gestionnaire = GestionnaireTaches()
gestionnaire.ajouter_tache("Apprendre Python", "haute")
gestionnaire.ajouter_tache("Faire les courses", "normale")
gestionnaire.ajouter_tache("Regarder un film", "basse")
gestionnaire.ajouter_tache("Finir le projet", "haute")

gestionnaire.afficher_taches()
gestionnaire.terminer_tache(0)
gestionnaire.afficher_taches()
gestionnaire.taches_par_priorite()

print("\n=== STATISTIQUES SUR UNE LISTE ===")


def analyser_liste_nombres(nombres):
    """Analyse une liste de nombres et retourne des statistiques"""
    if not nombres:
        return "Liste vide"

    return {
        "nombre_elements": len(nombres),
        "somme": sum(nombres),
        "moyenne": sum(nombres) / len(nombres),
        "minimum": min(nombres),
        "maximum": max(nombres),
        "mediane": sorted(nombres)[len(nombres) // 2],
        "nombres_pairs": [n for n in nombres if n % 2 == 0],
        "nombres_impairs": [n for n in nombres if n % 2 != 0]
    }


# Test de l'analyse
donnees = [12, 7, 3, 14, 9, 6, 11, 8, 15, 2]
stats = analyser_liste_nombres(donnees)

print(f"Données : {donnees}")
print("\n📊 Statistiques :")
for cle, valeur in stats.items():
    if isinstance(valeur, float):
        print(f"  {cle}: {valeur:.2f}")
    else:
        print(f"  {cle}: {valeur}")

print("\n=== MANIPULATION AVANCÉE ===")
# Filtrage et transformation
etudiants = [
    {"nom": "Alice", "note": 15},
    {"nom": "Bob", "note": 12},
    {"nom": "Charlie", "note": 18},
    {"nom": "Diana", "note": 14}
]

print("Étudiants :")
for etudiant in etudiants:
    print(f"  {etudiant['nom']}: {etudiant['note']}/20")

# Étudiants avec mention (note >= 14)
mentions = [e for e in etudiants if e["note"] >= 14]
print(f"\nÉtudiants avec mention : {[e['nom'] for e in mentions]}")

# Moyenne de la classe
moyenne_classe = sum(e["note"] for e in etudiants) / len(etudiants)
print(f"Moyenne de la classe : {moyenne_classe:.2f}/20")

print("\n🎉 Démonstration terminée ! Les listes sont un outil puissant pour organiser vos données.")