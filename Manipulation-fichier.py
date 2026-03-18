# Démonstration complète de la manipulation de fichiers Python

print("=== CRÉATION ET ÉCRITURE DE FICHIERS ===")

def creer_fichier_exemple():
    """Crée un fichier d'exemple avec du contenu"""
    contenu = """Bienvenue dans le monde des fichiers Python !

Ce fichier contient plusieurs lignes de texte.
Il sert d'exemple pour démontrer les opérations sur les fichiers.

Voici quelques informations :
- Python est fantastique
- Les fichiers permettent de sauvegarder des données
- La gestion des erreurs est importante

Fin du fichier d'exemple."""
    
    nom_fichier = "exemple_demo.txt"
    
    try:
        with open(nom_fichier, 'w', encoding='utf-8') as fichier:
            fichier.write(contenu)
        print(f"✅ Fichier créé : {nom_fichier}")
        return nom_fichier
    except Exception as e:
        print(f"❌ Erreur création fichier : {e}")
        return None

# Créer le fichier d'exemple
fichier_demo = creer_fichier_exemple()

print("\n=== LECTURE DE FICHIERS ===")

def lire_fichier_complet(nom_fichier):
    """Lit tout le contenu d'un fichier"""
    try:
        with open(nom_fichier, 'r', encoding='utf-8') as fichier:
            contenu = fichier.read()
        print(f"📖 Contenu complet de {nom_fichier} :")
        print("-" * 50)
        print(contenu)
        print("-" * 50)
        return contenu
    except FileNotFoundError:
        print(f"❌ Fichier {nom_fichier} non trouvé")
        return None
    except Exception as e:
        print(f"❌ Erreur lecture : {e}")
        return None

def lire_fichier_lignes(nom_fichier):
    """Lit un fichier ligne par ligne"""
    try:
        with open(nom_fichier, 'r', encoding='utf-8') as fichier:
            lignes = fichier.readlines()
        
        print(f"\n📋 Lecture ligne par ligne de {nom_fichier} :")
        for i, ligne in enumerate(lignes, 1):
            ligne_nettoyee = ligne.strip()
            if ligne_nettoyee:  # Ignorer les lignes vides
                print(f"  Ligne {i:2d}: {ligne_nettoyee}")
        
        return lignes
    except Exception as e:
        print(f"❌ Erreur lecture lignes : {e}")
        return []

# Tests de lecture
if fichier_demo:
    contenu = lire_fichier_complet(fichier_demo)
    lignes = lire_fichier_lignes(fichier_demo)

print("\n=== AJOUT DE CONTENU ===")

def ajouter_contenu(nom_fichier, nouveau_contenu):
    """Ajoute du contenu à la fin d'un fichier"""
    try:
        with open(nom_fichier, 'a', encoding='utf-8') as fichier:
            fichier.write(nouveau_contenu)
        print(f"✅ Contenu ajouté à {nom_fichier}")
        return True
    except Exception as e:
        print(f"❌ Erreur ajout : {e}")
        return False

# Ajouter du contenu
if fichier_demo:
    nouveau_contenu = "\n\n--- CONTENU AJOUTÉ ---\nCette ligne a été ajoutée après la création du fichier.\nTimestamp: 2024-01-15 10:30:00"
    ajouter_contenu(fichier_demo, nouveau_contenu)
    
    # Relire le fichier pour voir les changements
    print("\nContenu après ajout :")
    lire_fichier_lignes(fichier_demo)

print("\n=== GESTION DES CHEMINS AVEC PATHLIB ===")

from pathlib import Path

def demonstrer_pathlib():
    """Démontre l'utilisation de pathlib"""
    
    # Créer des chemins
    dossier_principal = Path("demo_fichiers")
    sous_dossier = dossier_principal / "sous_dossier"
    fichier_test = sous_dossier / "test.txt"
    
    print(f"📁 Dossier principal : {dossier_principal}")
    print(f"📁 Sous-dossier : {sous_dossier}")
    print(f"📄 Fichier test : {fichier_test}")
    
    # Créer les dossiers
    sous_dossier.mkdir(parents=True, exist_ok=True)
    print(f"✅ Dossiers créés")
    
    # Créer un fichier dans le sous-dossier
    contenu_test = "Fichier créé avec pathlib\nDans un sous-dossier"
    fichier_test.write_text(contenu_test, encoding='utf-8')
    print(f"✅ Fichier créé : {fichier_test}")
    
    # Informations sur le fichier
    if fichier_test.exists():
        stat = fichier_test.stat()
        print(f"📊 Informations sur {fichier_test.name} :")
        print(f"  Taille : {stat.st_size} octets")
        print(f"  Extension : {fichier_test.suffix}")
        print(f"  Nom sans extension : {fichier_test.stem}")
        print(f"  Dossier parent : {fichier_test.parent}")
    
    return dossier_principal, fichier_test

dossier_demo, fichier_pathlib = demonstrer_pathlib()

print("\n=== FICHIERS JSON ===")

import json

def demonstrer_json():
    """Démontre l'utilisation des fichiers JSON"""
    
    # Données à sauvegarder
    donnees_utilisateur = {
        "profil": {
            "nom": "Alice Dupont",
            "age": 28,
            "email": "alice@example.com"
        },
        "preferences": {
            "theme": "sombre",
            "langue": "fr",
            "notifications": True
        },
        "historique": [
            {"action": "connexion", "timestamp": "2024-01-15T09:00:00"},
            {"action": "modification_profil", "timestamp": "2024-01-15T09:15:00"},
            {"action": "sauvegarde", "timestamp": "2024-01-15T09:30:00"}
        ],
        "statistiques": {
            "connexions_total": 42,
            "temps_utilisation_minutes": 1250,
            "derniere_connexion": "2024-01-15T09:00:00"
        }
    }
    
    # Sauvegarder en JSON
    fichier_json = "donnees_utilisateur.json"
    try:
        with open(fichier_json, 'w', encoding='utf-8') as f:
            json.dump(donnees_utilisateur, f, indent=2, ensure_ascii=False)
        print(f"✅ Données sauvegardées en JSON : {fichier_json}")
    except Exception as e:
        print(f"❌ Erreur sauvegarde JSON : {e}")
        return None
    
    # Lire depuis JSON
    try:
        with open(fichier_json, 'r', encoding='utf-8') as f:
            donnees_lues = json.load(f)
        
        print(f"📖 Données lues depuis JSON :")
        print(f"  Nom : {donnees_lues['profil']['nom']}")
        print(f"  Âge : {donnees_lues['profil']['age']} ans")
        print(f"  Thème : {donnees_lues['preferences']['theme']}")
        print(f"  Connexions : {donnees_lues['statistiques']['connexions_total']}")
        print(f"  Historique : {len(donnees_lues['historique'])} actions")
        
        return donnees_lues
    except Exception as e:
        print(f"❌ Erreur lecture JSON : {e}")
        return None

donnees_json = demonstrer_json()

print("\n=== FICHIERS CSV ===")

import csv

def demonstrer_csv():
    """Démontre l'utilisation des fichiers CSV"""
    
    # Données d'exemple (notes d'étudiants)
    etudiants_donnees = [
        ["Nom", "Prénom", "Âge", "Matière", "Note", "Mention"],
        ["Dupont", "Alice", 20, "Python", 18, "Très bien"],
        ["Martin", "Bob", 22, "Python", 15, "Bien"],
        ["Bernard", "Charlie", 19, "Python", 12, "Assez bien"],
        ["Durand", "Diana", 21, "Python", 16, "Bien"],
        ["Moreau", "Eve", 20, "Python", 19, "Très bien"]
    ]
    
    # Écrire en CSV
    fichier_csv = "notes_etudiants.csv"
    try:
        with open(fichier_csv, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerows(etudiants_donnees)
        print(f"✅ Données sauvegardées en CSV : {fichier_csv}")
    except Exception as e:
        print(f"❌ Erreur sauvegarde CSV : {e}")
        return None
    
    # Lire depuis CSV
    try:
        with open(fichier_csv, 'r', encoding='utf-8') as f:
            reader = csv.reader(f)
            donnees_lues = list(reader)
        
        print(f"📖 Données lues depuis CSV :")
        
        # Afficher l'en-tête
        en_tetes = donnees_lues[0]
        print(f"  En-têtes : {' | '.join(en_tetes)}")
        print("  " + "-" * 60)
        
        # Afficher les données
        for ligne in donnees_lues[1:]:
            print(f"  {' | '.join(ligne)}")
        
        # Calculer la moyenne
        notes = [float(ligne[4]) for ligne in donnees_lues[1:]]
        moyenne = sum(notes) / len(notes)
        print(f"\n  📊 Moyenne de la classe : {moyenne:.2f}/20")
        
        return donnees_lues
    except Exception as e:
        print(f"❌ Erreur lecture CSV : {e}")
        return None

donnees_csv = demonstrer_csv()

print("\n=== GESTIONNAIRE DE LOGS ===")

from datetime import datetime

class LoggerSimple:
    """Gestionnaire de logs simple"""
    
    def __init__(self, fichier_log="demo.log"):
        self.fichier = fichier_log
        self.niveaux = {
            "INFO": "ℹ️",
            "WARNING": "⚠️", 
            "ERROR": "❌",
            "DEBUG": "🔍"
        }
    
    def log(self, niveau, message):
        """Écrit une entrée dans le log"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        icone = self.niveaux.get(niveau, "📝")
        ligne = f"[{timestamp}] {niveau} {icone} : {message}\n"
        
        try:
            with open(self.fichier, 'a', encoding='utf-8') as f:
                f.write(ligne)
            print(f"📝 Log {niveau}: {message}")
        except Exception as e:
            print(f"❌ Erreur écriture log : {e}")
    
    def info(self, message):
        self.log("INFO", message)
    
    def warning(self, message):
        self.log("WARNING", message)
    
    def error(self, message):
        self.log("ERROR", message)
    
    def debug(self, message):
        self.log("DEBUG", message)
    
    def lire_logs(self, nb_lignes=5):
        """Lit les dernières lignes du log"""
        try:
            with open(self.fichier, 'r', encoding='utf-8') as f:
                lignes = f.readlines()
            
            print(f"\n📋 Dernières {min(nb_lignes, len(lignes))} entrées du log :")
            for ligne in lignes[-nb_lignes:]:
                print(f"  {ligne.strip()}")
        except FileNotFoundError:
            print("📋 Aucun fichier de log trouvé")
        except Exception as e:
            print(f"❌ Erreur lecture log : {e}")

# Utilisation du logger
logger = LoggerSimple("demo_app.log")

logger.info("Application démarrée")
logger.debug("Chargement des fichiers de configuration")
logger.info("Fichiers JSON et CSV traités avec succès")
logger.warning("Utilisation mémoire élevée détectée")
logger.error("Tentative d'accès à un fichier inexistant")
logger.info("Démonstration terminée")

# Afficher les logs
logger.lire_logs(6)

print("\n=== ANALYSEUR DE FICHIER TEXTE ===")

def analyser_fichier_texte(nom_fichier):
    """Analyse un fichier texte et génère des statistiques"""
    try:
        with open(nom_fichier, 'r', encoding='utf-8') as f:
            contenu = f.read()
        
        # Statistiques de base
        lignes = contenu.splitlines()
        mots = contenu.split()
        caracteres = len(contenu)
        caracteres_sans_espaces = len(contenu.replace(" ", ""))
        
        # Analyse des mots
        mots_uniques = set(mot.lower().strip('.,!?;:"()[]') for mot in mots)
        
        # Longueur moyenne des mots
        longueur_mots = [len(mot.strip('.,!?;:"()[]')) for mot in mots if mot.strip('.,!?;:"()[]')]
        longueur_moyenne = sum(longueur_mots) / len(longueur_mots) if longueur_mots else 0
        
        # Mot le plus long
        mot_plus_long = max(mots, key=lambda x: len(x.strip('.,!?;:"()[]'))) if mots else ""
        
        print(f"📊 ANALYSE DE {nom_fichier} :")
        print(f"  📏 Caractères total : {caracteres:,}")
        print(f"  📏 Caractères (sans espaces) : {caracteres_sans_espaces:,}")
        print(f"  📄 Lignes : {len(lignes):,}")
        print(f"  📄 Lignes non vides : {len([l for l in lignes if l.strip()]):,}")
        print(f"  📝 Mots total : {len(mots):,}")
        print(f"  📝 Mots uniques : {len(mots_uniques):,}")
        print(f"  📐 Longueur moyenne des mots : {longueur_moyenne:.2f} caractères")
        print(f"  🏆 Mot le plus long : '{mot_plus_long.strip('.,!?;:"()[]')}'")
        
        # Fréquence des caractères
        from collections import Counter
        compteur_chars = Counter(contenu.lower())
        chars_frequents = compteur_chars.most_common(5)
        
        print(f"\n  🔤 Top 5 caractères les plus fréquents :")
        for char, freq in chars_frequents:
            if char == ' ':
                char_display = 'espace'
            elif char == '\n':
                char_display = 'nouvelle ligne'
            else:
                char_display = f"'{char}'"
            pourcentage = (freq / caracteres) * 100
            print(f"    {char_display}: {freq} fois ({pourcentage:.1f}%)")
        
        return {
            "caracteres": caracteres,
            "lignes": len(lignes),
            "mots": len(mots),
            "mots_uniques": len(mots_uniques),
            "longueur_moyenne": longueur_moyenne
        }
        
    except Exception as e:
        print(f"❌ Erreur analyse : {e}")
        return None

# Analyser le fichier d'exemple
if fichier_demo:
    stats = analyser_fichier_texte(fichier_demo)

print("\n=== NETTOYAGE DES FICHIERS DE DÉMONSTRATION ===")

def nettoyer_fichiers_demo():
    """Supprime les fichiers créés pour la démonstration"""
    fichiers_a_supprimer = [
        "exemple_demo.txt",
        "donnees_utilisateur.json", 
        "notes_etudiants.csv",
        "demo_app.log"
    ]
    
    dossiers_a_supprimer = ["demo_fichiers"]
    
    # Supprimer les fichiers
    for fichier in fichiers_a_supprimer:
        try:
            Path(fichier).unlink(missing_ok=True)
            print(f"🗑️ Fichier supprimé : {fichier}")
        except Exception as e:
            print(f"❌ Erreur suppression {fichier} : {e}")
    
    # Supprimer les dossiers
    import shutil
    for dossier in dossiers_a_supprimer:
        try:
            if Path(dossier).exists():
                shutil.rmtree(dossier)
                print(f"🗑️ Dossier supprimé : {dossier}")
        except Exception as e:
            print(f"❌ Erreur suppression {dossier} : {e}")

# Demander si on veut nettoyer (pour la démo, on ne nettoie pas automatiquement)
print("\n💡 Les fichiers de démonstration ont été créés.")
print("   Vous pouvez les examiner ou les supprimer manuellement.")
print("   Pour les supprimer automatiquement, décommentez la ligne suivante :")
print("   # nettoyer_fichiers_demo()")

print("\n🎉 Démonstration terminée ! Vous maîtrisez maintenant la manipulation de fichiers en Python.")
print("\n📚 Récapitulatif des concepts abordés :")
print("  ✅ Lecture et écriture de fichiers texte")
print("  ✅ Gestion des chemins avec pathlib")
print("  ✅ Fichiers JSON pour les données structurées")
print("  ✅ Fichiers CSV pour les données tabulaires")
print("  ✅ Système de logs pour le suivi")
print("  ✅ Analyse de fichiers texte")
print("  ✅ Gestion d'erreurs et bonnes pratiques")
#
# 🎯 Points clés à retenir :

  # with : Toujours utiliser pour la gestion automatique des ressources
   # Modes : 'r' (lecture), 'w' (écriture), 'a' (ajout)
    #Encodage : Spécifier 'utf-8' pour éviter les problèmes
    #Gestion d'erreurs : try-except pour FileNotFoundError, PermissionError
    #pathlib : Module moderne pour la gestion des chemins
    #Formats : JSON pour les données structurées, CSV pour les tableaux
    #Gros fichiers : Lire ligne par ligne pour économiser la mémoire