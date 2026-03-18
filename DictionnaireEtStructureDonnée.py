# Démonstration complète des dictionnaires Python

print("=== CRÉATION ET ACCÈS AUX DICTIONNAIRES ===")

# Différentes façons de créer des dictionnaires
personne = {
    "nom": "Alice",
    "age": 25,
    "ville": "Paris",
    "profession": "Développeuse"
}

# Dictionnaire avec différents types de valeurs
produit = {
    "nom": "Ordinateur portable",
    "prix": 899.99,
    "en_stock": True,
    "categories": ["informatique", "bureautique"],
    "specifications": {
        "processeur": "Intel i7",
        "ram": "16GB",
        "stockage": "512GB SSD"
    }
}

print("Informations personnelles :")
print(f"  Nom : {personne['nom']}")
print(f"  Âge : {personne['age']} ans")
print(f"  Ville : {personne['ville']}")

# Accès sécurisé avec get()
email = personne.get("email", "Non renseigné")
print(f"  Email : {email}")

print("\n=== MODIFICATION DES DICTIONNAIRES ===")

# Ajouter de nouvelles clés
personne["email"] = "alice@email.com"
personne["telephone"] = "01.23.45.67.89"

# Modifier une valeur existante
personne["age"] = 26

print("Après modifications :")
for cle, valeur in personne.items():
    print(f"  {cle}: {valeur}")

print("\n=== MÉTHODES DES DICTIONNAIRES ===")

notes_classe = {
    "Alice": 15,
    "Bob": 18,
    "Charlie": 12,
    "Diana": 16,
    "Eve": 14
}

print("Notes de la classe :")
print(f"Étudiants : {list(notes_classe.keys())}")
print(f"Notes : {list(notes_classe.values())}")
print(f"Moyenne : {sum(notes_classe.values()) / len(notes_classe):.2f}")

# Trouver la meilleure note
meilleur_etudiant = max(notes_classe, key=notes_classe.get)
meilleure_note = notes_classe[meilleur_etudiant]
print(f"Meilleur étudiant : {meilleur_etudiant} avec {meilleure_note}/20")

print("\n=== PARCOURS DES DICTIONNAIRES ===")

print("Détail des notes :")
for nom, note in notes_classe.items():
    if note >= 16:
        mention = "Très bien"
    elif note >= 14:
        mention = "Bien"
    elif note >= 12:
        mention = "Assez bien"
    else:
        mention = "Passable"
    print(f"  {nom}: {note}/20 - {mention}")

print("\n=== DICTIONNAIRES IMBRIQUÉS ===")

bibliotheque = {
    "fiction": {
        "1984": {
            "auteur": "George Orwell",
            "annee": 1949,
            "pages": 328,
            "disponible": True
        },
        "Le Petit Prince": {
            "auteur": "Antoine de Saint-Exupéry",
            "annee": 1943,
            "pages": 96,
            "disponible": False
        }
    },
    "science": {
        "Une brève histoire du temps": {
            "auteur": "Stephen Hawking",
            "annee": 1988,
            "pages": 256,
            "disponible": True
        }
    }
}

print("Catalogue de la bibliothèque :")
for categorie, livres in bibliotheque.items():
    print(f"\n{categorie.upper()} :")
    for titre, infos in livres.items():
        statut = "✅ Disponible" if infos["disponible"] else "❌ Emprunté"
        print(f"  📖 {titre}")
        print(f"     Auteur : {infos['auteur']}")
        print(f"     Année : {infos['annee']}")
        print(f"     Pages : {infos['pages']}")
        print(f"     Statut : {statut}")

print("\n=== COMPRÉHENSIONS DE DICTIONNAIRES ===")

# Créer un dictionnaire des carrés
carres = {x: x**2 for x in range(1, 6)}
print(f"Carrés : {carres}")

# Filtrer les notes supérieures à 14
bonnes_notes = {nom: note for nom, note in notes_classe.items() if note >= 14}
print(f"Bonnes notes (≥14) : {bonnes_notes}")

# Transformer les valeurs
notes_sur_100 = {nom: note * 5 for nom, note in notes_classe.items()}
print(f"Notes sur 100 : {notes_sur_100}")

# Inverser un dictionnaire
codes_pays = {"FR": "France", "US": "États-Unis", "JP": "Japon"}
pays_codes = {pays: code for code, pays in codes_pays.items()}
print(f"Pays vers codes : {pays_codes}")

print("\n=== FUSION ET COPIE ===")

dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}
dict3 = {"b": 20, "e": 5}

# Fusion avec update()
dict_fusionne = dict1.copy()
dict_fusionne.update(dict2)
dict_fusionne.update(dict3)
print(f"Dictionnaire fusionné : {dict_fusionne}")

# Fusion avec l'opérateur | (Python 3.9+)
try:
    dict_moderne = dict1 | dict2 | dict3
    print(f"Fusion moderne : {dict_moderne}")
except TypeError:
    print("Opérateur | non disponible (Python < 3.9)")

print("\n=== EXEMPLE PRATIQUE : GESTIONNAIRE D'INVENTAIRE ===")

class InventaireSimple:
    def __init__(self):
        self.produits = {}
    
    def ajouter_produit(self, nom, quantite, prix):
        if nom in self.produits:
            self.produits[nom]["quantite"] += quantite
        else:
            self.produits[nom] = {
                "quantite": quantite,
                "prix": prix,
                "valeur": quantite * prix
            }
        self.produits[nom]["valeur"] = self.produits[nom]["quantite"] * self.produits[nom]["prix"]
        print(f"✅ {nom} ajouté/mis à jour")
    
    def vendre(self, nom, quantite):
        if nom not in self.produits:
            print(f"❌ Produit {nom} non trouvé")
            return False
        
        if self.produits[nom]["quantite"] < quantite:
            print(f"❌ Stock insuffisant pour {nom}")
            return False
        
        self.produits[nom]["quantite"] -= quantite
        self.produits[nom]["valeur"] = self.produits[nom]["quantite"] * self.produits[nom]["prix"]
        chiffre_affaires = quantite * self.produits[nom]["prix"]
        print(f"✅ Vente de {quantite} {nom} - CA: {chiffre_affaires:.2f}€")
        return True
    
    def afficher_inventaire(self):
        if not self.produits:
            print("Inventaire vide")
            return
        
        print("\n📦 INVENTAIRE :")
        print("-" * 50)
        valeur_totale = 0
        for nom, infos in self.produits.items():
            print(f"{nom:<15} | Qté: {infos['quantite']:<5} | Prix: {infos['prix']:<8.2f}€ | Valeur: {infos['valeur']:<8.2f}€")
            valeur_totale += infos['valeur']
        print("-" * 50)
        print(f"{'VALEUR TOTALE':<15} | {valeur_totale:>32.2f}€")

# Test de l'inventaire
inventaire = InventaireSimple()

inventaire.ajouter_produit("Pommes", 100, 2.50)
inventaire.ajouter_produit("Bananes", 80, 1.80)
inventaire.ajouter_produit("Oranges", 60, 3.00)

inventaire.vendre("Pommes", 20)
inventaire.vendre("Bananes", 15)

inventaire.afficher_inventaire()

print("\n=== STATISTIQUES ET ANALYSE ===")

def analyser_donnees_ventes(ventes):
    """Analyse des données de ventes"""
    # ventes = {"produit": [prix1, prix2, ...]}
    
    statistiques = {}
    
    for produit, prix_list in ventes.items():
        if prix_list:  # Vérifier que la liste n'est pas vide
            statistiques[produit] = {
                "total_ventes": len(prix_list),
                "chiffre_affaires": sum(prix_list),
                "prix_moyen": sum(prix_list) / len(prix_list),
                "prix_min": min(prix_list),
                "prix_max": max(prix_list)
            }
    
    return statistiques

# Données de test
donnees_ventes = {
    "Ordinateurs": [899, 1299, 799, 1099, 999],
    "Téléphones": [299, 599, 399, 799, 499],
    "Tablettes": [199, 399, 299, 499]
}

stats_ventes = analyser_donnees_ventes(donnees_ventes)

print("📊 ANALYSE DES VENTES :")
for produit, stats in stats_ventes.items():
    print(f"\n{produit} :")
    print(f"  Nombre de ventes : {stats['total_ventes']}")
    print(f"  Chiffre d'affaires : {stats['chiffre_affaires']:.2f}€")
    print(f"  Prix moyen : {stats['prix_moyen']:.2f}€")
    print(f"  Prix min/max : {stats['prix_min']:.2f}€ / {stats['prix_max']:.2f}€")

print("\n=== RECHERCHE ET FILTRAGE ===")

def rechercher_dans_dictionnaire(data, critere, valeur):
    """Recherche dans un dictionnaire selon un critère"""
    resultats = {}
    
    for cle, infos in data.items():
        if isinstance(infos, dict) and critere in infos:
            if infos[critere] == valeur:
                resultats[cle] = infos
    
    return resultats

# Base de données d'employés
employes = {
    "emp001": {"nom": "Alice", "departement": "IT", "salaire": 45000},
    "emp002": {"nom": "Bob", "departement": "Marketing", "salaire": 40000},
    "emp003": {"nom": "Charlie", "departement": "IT", "salaire": 50000},
    "emp004": {"nom": "Diana", "departement": "RH", "salaire": 42000}
}

# Recherche par département
employes_it = rechercher_dans_dictionnaire(employes, "departement", "IT")
print("Employés du département IT :")
for emp_id, infos in employes_it.items():
    print(f"  {emp_id}: {infos['nom']} - {infos['salaire']}€")

# Filtrage par salaire
employes_bien_payes = {
    emp_id: infos for emp_id, infos in employes.items() 
    if infos["salaire"] >= 45000
}
print(f"\nEmployés avec salaire ≥ 45000€ : {len(employes_bien_payes)}")
for emp_id, infos in employes_bien_payes.items():
    print(f"  {infos['nom']}: {infos['salaire']}€")

print("\n=== CACHE ET MÉMORISATION ===")

class CacheSimple:
    def __init__(self):
        self.cache = {}
        self.hits = 0
        self.misses = 0
    
    def get(self, cle):
        if cle in self.cache:
            self.hits += 1
            return self.cache[cle]
        else:
            self.misses += 1
            return None
    
    def put(self, cle, valeur):
        self.cache[cle] = valeur
    
    def statistiques(self):
        total = self.hits + self.misses
        taux_hit = (self.hits / total * 100) if total > 0 else 0
        return {
            "hits": self.hits,
            "misses": self.misses,
            "taux_hit": f"{taux_hit:.1f}%",
            "taille_cache": len(self.cache)
        }

# Test du cache
cache = CacheSimple()

# Simulation de calculs coûteux
def calcul_couteux(n):
    """Simule un calcul coûteux (factorielle)"""
    result = cache.get(f"fact_{n}")
    if result is not None:
        print(f"Cache hit pour factorielle({n})")
        return result
    
    print(f"Calcul de factorielle({n})")
    result = 1
    for i in range(1, n + 1):
        result *= i
    
    cache.put(f"fact_{n}", result)
    return result

# Tests
print("Tests du cache :")
print(f"5! = {calcul_couteux(5)}")
print(f"3! = {calcul_couteux(3)}")
print(f"5! = {calcul_couteux(5)}")  # Cache hit
print(f"7! = {calcul_couteux(7)}")

print(f"\nStatistiques du cache : {cache.statistiques()}")

print("\n=== CONFIGURATION ET PARAMÈTRES  ===")

# Dictionnaire de configuration
config_app = {
    "database": {
        "host": "localhost",
        "port": 5432,
        "name": "myapp",
        "user": "admin"
    },
    "server": {
        "host": "0.0.0.0",
        "port": 8080,
        "debug": True
    },
    "features": {
        "auth_enabled": True,
        "cache_enabled": True,
        "logging_level": "INFO"
    }
}

def get_config_value(config, path):
    """Récupère une valeur de configuration par chemin (ex: 'database.host')"""
    keys = path.split('.')
    value = config
    
    for key in keys:
        if isinstance(value, dict) and key in value:
            value = value[key]
        else:
            return None
    
    return value

# Tests de configuration
print("Configuration de l'application :")
print(f"Host de la DB : {get_config_value(config_app, 'database.host')}")
print(f"Port du serveur : {get_config_value(config_app, 'server.port')}")
print(f"Debug activé : {get_config_value(config_app, 'server.debug')}")
print(f"Niveau de log : {get_config_value(config_app, 'features.logging_level')}")

print("\n🎉 Démonstration terminée ! Les dictionnaires sont parfaits pour organiser des données structurées.")
#🎯 Points clés à retenir :

  #  Création : {clé: valeur, ...} ou dict()
  #  Accès : dict[clé] ou dict.get(clé, défaut)
  #  Modification : dict[clé] = valeur
  #  Suppression : del dict[clé], dict.pop(clé)
  # Méthodes : keys(), values(), items(), update()
  # Parcours : for clé, valeur in dict.items()
  # Compréhensions : {clé: valeur for ... in ... if ...}
  # Clés : Doivent être hashables (str, int, tuple)
