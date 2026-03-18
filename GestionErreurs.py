# Démonstration complète de la gestion des erreurs Python

print("=== ERREURS COURANTES ET LEUR GESTION ===")

def demonstrer_erreurs_courantes():
    """Montre les erreurs les plus fréquentes et leur gestion"""
    
    # 1. ZeroDivisionError
    print("1. Division par zéro :")
    try:
        resultat = 10 / 0
    except ZeroDivisionError as e:
        print(f"   ❌ Erreur capturée : {e}")
    
    # 2. IndexError
    print("\n2. Index hors limites :")
    try:
        liste = [1, 2, 3]
        element = liste[10]
    except IndexError as e:
        print(f"   ❌ Erreur capturée : {e}")
    
    # 3. KeyError
    print("\n3. Clé inexistante :")
    try:
        dictionnaire = {"nom": "Alice", "age": 25}
        valeur = dictionnaire["email"]
    except KeyError as e:
        print(f"   ❌ Erreur capturée : {e}")
    
    # 4. TypeError
    print("\n4. Type incorrect :")
    try:
        resultat = "texte" + 5
    except TypeError as e:
        print(f"   ❌ Erreur capturée : {e}")
    
    # 5. ValueError
    print("\n5. Valeur incorrecte :")
    try:
        nombre = int("abc")
    except ValueError as e:
        print(f"   ❌ Erreur capturée : {e}")

demonstrer_erreurs_courantes()

print("\n=== GESTION MULTIPLE D'ERREURS ===")

def calculer_moyenne_securisee(notes):
    """Calcule une moyenne avec gestion complète d'erreurs"""
    try:
        # Vérification du type
        if not isinstance(notes, (list, tuple)):
            raise TypeError("Les notes doivent être dans une liste ou un tuple")
        
        # Vérification que la liste n'est pas vide
        if len(notes) == 0:
            raise ValueError("La liste de notes ne peut pas être vide")
        
        # Vérification que toutes les notes sont des nombres
        for i, note in enumerate(notes):
            if not isinstance(note, (int, float)):
                raise TypeError(f"La note à l'index {i} n'est pas un nombre : {note}")
            if note < 0 or note > 20:
                raise ValueError(f"La note à l'index {i} doit être entre 0 et 20 : {note}")
        
        # Calcul de la moyenne
        moyenne = sum(notes) / len(notes)
        return moyenne
        
    except TypeError as e:
        print(f"❌ Erreur de type : {e}")
        return None
    except ValueError as e:
        print(f"❌ Erreur de valeur : {e}")
        return None
    except Exception as e:
        print(f"❌ Erreur inattendue : {e}")
        return None

# Tests de la fonction sécurisée
tests_notes = [
    [15, 18, 12, 16],           # Valide
    [],                         # Liste vide
    "abc",                      # Type incorrect
    [15, "abc", 12],           # Note non numérique
    [15, 25, 12],              # Note hors limites
    None                        # None
]

print("Tests de calcul de moyenne :")
for i, notes in enumerate(tests_notes, 1):
    print(f"\nTest {i} avec {notes} :")
    moyenne = calculer_moyenne_securisee(notes)
    if moyenne is not None:
        print(f"   ✅ Moyenne : {moyenne:.2f}")

print("\n=== STRUCTURE TRY-EXCEPT-ELSE-FINALLY ===")

def traitement_complet(donnees):
    """Démontre la structure complète try-except-else-finally"""
    print(f"🔄 Début du traitement de : {donnees}")
    
    try:
        # Simulation d'un traitement qui peut échouer
        if donnees is None:
            raise ValueError("Les données ne peuvent pas être None")
        
        if not isinstance(donnees, (list, str, dict)):
            raise TypeError("Type de données non supporté")
        
        # Traitement selon le type
        if isinstance(donnees, list):
            resultat = len(donnees)
        elif isinstance(donnees, str):
            resultat = len(donnees.split())
        elif isinstance(donnees, dict):
            resultat = len(donnees.keys())
        
        print(f"   📊 Traitement réussi")
        return resultat
        
    except ValueError as e:
        print(f"   ❌ Erreur de valeur : {e}")
        return -1
    except TypeError as e:
        print(f"   ❌ Erreur de type : {e}")
        return -1
    else:
        print(f"   ✅ Aucune erreur détectée")
    finally:
        print(f"   🏁 Nettoyage terminé pour : {type(donnees).__name__}")

# Tests de la structure complète
donnees_test = [
    [1, 2, 3, 4],
    "Bonjour le monde",
    {"nom": "Alice", "age": 25},
    None,
    123
]

print("Tests de traitement complet :")
for donnees in donnees_test:
    resultat = traitement_complet(donnees)
    print(f"   Résultat : {resultat}\n")

print("=== EXCEPTIONS PERSONNALISÉES ===")

class ErreurValidationEmail(Exception):
    """Exception personnalisée pour la validation d'email"""
    def __init__(self, email, raison):
        self.email = email
        self.raison = raison
        super().__init__(f"Email invalide '{email}' : {raison}")

class ErreurValidationAge(Exception):
    """Exception personnalisée pour la validation d'âge"""
    def __init__(self, age, message="Âge invalide"):
        self.age = age
        super().__init__(f"{message} : {age}")

def valider_utilisateur(nom, email, age):
    """Valide un utilisateur avec exceptions personnalisées"""
    erreurs = []
    
    # Validation du nom
    try:
        if not nom or len(nom.strip()) < 2:
            raise ValueError("Le nom doit faire au moins 2 caractères")
    except ValueError as e:
        erreurs.append(f"Nom : {e}")
    
    # Validation de l'email
    try:
        if not email:
            raise ErreurValidationEmail(email, "Email vide")
        if "@" not in email:
            raise ErreurValidationEmail(email, "Manque le symbole @")
        if "." not in email.split("@")[1]:
            raise ErreurValidationEmail(email, "Domaine invalide")
    except ErreurValidationEmail as e:
        erreurs.append(str(e))
    
    # Validation de l'âge
    try:
        if not isinstance(age, int):
            raise ErreurValidationAge(age, "L'âge doit être un entier")
        if age < 0:
            raise ErreurValidationAge(age, "L'âge ne peut pas être négatif")
        if age > 150:
            raise ErreurValidationAge(age, "L'âge ne peut pas dépasser 150")
    except ErreurValidationAge as e:
        erreurs.append(str(e))
    
    return len(erreurs) == 0, erreurs

# Tests de validation avec exceptions personnalisées
utilisateurs_test = [
    ("Alice Dupont", "alice@email.com", 25),
    ("", "email_sans_arobase", -5),
    ("Bob", "bob@", 200),
    ("Charlie", "charlie@test.fr", "abc")
]

print("Tests de validation d'utilisateurs :")
for nom, email, age in utilisateurs_test:
    print(f"\nValidation de : {nom}, {email}, {age}")
    valide, erreurs = valider_utilisateur(nom, email, age)
    
    if valide:
        print("   ✅ Utilisateur valide")
    else:
        print("   ❌ Erreurs détectées :")
        for erreur in erreurs:
            print(f"      - {erreur}")

print("\n=== GESTION DE FICHIERS AVEC ERREURS ===")

def lire_fichier_securise(nom_fichier):
    """Lit un fichier avec gestion complète d'erreurs"""
    try:
        print(f"📖 Tentative de lecture de {nom_fichier}")
        
        # Simulation de lecture (on ne peut pas vraiment lire de fichiers ici)
        if nom_fichier == "fichier_inexistant.txt":
            raise FileNotFoundError(f"Le fichier {nom_fichier} n'existe pas")
        elif nom_fichier == "fichier_protege.txt":
            raise PermissionError(f"Pas de permission pour lire {nom_fichier}")
        elif nom_fichier == "fichier_corrompu.txt":
            raise UnicodeDecodeError("utf-8", b"", 0, 1, "Fichier corrompu")
        else:
            # Simulation d'un contenu
            contenu = f"Contenu simulé du fichier {nom_fichier}"
            return contenu
            
    except FileNotFoundError as e:
        print(f"   ❌ Fichier non trouvé : {e}")
        return None
    except PermissionError as e:
        print(f"   ❌ Permission refusée : {e}")
        return None
    except UnicodeDecodeError as e:
        print(f"   ❌ Erreur d'encodage : {e}")
        return None
    except Exception as e:
        print(f"   ❌ Erreur inattendue : {e}")
        return None
    else:
        print(f"   ✅ Fichier lu avec succès")
    finally:
        print(f"   🔄 Opération de lecture terminée")

# Tests de lecture de fichiers
fichiers_test = [
    "document.txt",
    "fichier_inexistant.txt",
    "fichier_protege.txt",
    "fichier_corrompu.txt"
]

print("Tests de lecture de fichiers :")
for fichier in fichiers_test:
    contenu = lire_fichier_securise(fichier)
    if contenu:
        print(f"   📄 Contenu : {contenu[:50]}...")
    print()

print("=== RETRY ET RÉCUPÉRATION ===")

from ctypes import Structure
import random

def operation_instable():
    """Simule une opération qui peut échouer"""
    if random.random() < 0.6:  # 60% de chance d'échouer
        raise ConnectionError("Erreur de connexion temporaire")
    return "Opération réussie"

def executer_avec_retry(operation, max_tentatives=3):
    """Exécute une opération avec retry automatique"""
    for tentative in range(max_tentatives):
        try:
            print(f"   🔄 Tentative {tentative + 1}/{max_tentatives}")
            resultat = operation()
            print(f"   ✅ Succès à la tentative {tentative + 1}")
            return resultat
        except Exception as e:
            print(f"   ❌ Échec tentative {tentative + 1} : {e}")
            if tentative == max_tentatives - 1:
                print(f"   💥 Échec définitif après {max_tentatives} tentatives")
                raise
    
    return None

# Test du système de retry
print("Test du système de retry :")
try:
    resultat = executer_avec_retry(operation_instable, max_tentatives=4)
    print(f"🎉 Résultat final : {resultat}")
except Exception as e:
    print(f"😞 Impossible de récupérer : {e}")

print("\n=== LOGGING DES ERREURS ===")

import logging

# Configuration simple du logging
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger(__name__)

def traitement_avec_logging(donnees):
    """Traite des données avec logging des erreurs"""
    logger.info(f"Début du traitement de {len(donnees) if hasattr(donnees, '__len__') else 'données'}")
    
    try:
        if not donnees:
            raise ValueError("Données vides")
        
        # Simulation de traitement
        resultats = []
        for i, item in enumerate(donnees):
            try:
                if isinstance(item, (int, float)):
                    resultat = item * 2
                    resultats.append(resultat)
                    logger.debug(f"Item {i} traité : {item} -> {resultat}")
                else:
                    raise TypeError(f"Type non supporté : {type(item)}")
            except TypeError as e:
                logger.warning(f"Item {i} ignoré : {e}")
                continue
        
        logger.info(f"Traitement terminé : {len(resultats)} items traités")
        return resultats
        
    except ValueError as e:
        logger.error(f"Erreur de validation : {e}")
        return []
    except Exception as e:
        logger.critical(f"Erreur critique : {e}")
        return []

# Test avec logging
donnees_test = [1, 2, "abc", 4.5, None, 6]
print("\nTest avec logging :")
resultats = traitement_avec_logging(donnees_test)
print(f"Résultats finaux : {resultats}")

print("\n=== GESTIONNAIRE DE CONTEXTE PERSONNALISÉ ===")

class GestionnaireRessource:
    """Gestionnaire de contexte personnalisé pour démontrer try/finally"""
    
    def __init__(self, nom_ressource):
        self.nom = nom_ressource
        self.ressource_ouverte = False
    
    def __enter__(self):
        print(f"🔌 Ouverture de la ressource : {self.nom}")
        self.ressource_ouverte = True
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        print(f"🔌 Fermeture de la ressource : {self.nom}")
        self.ressource_ouverte = False
        
        if exc_type:
            print(f"   ⚠️ Erreur détectée : {exc_type.__name__}: {exc_val}")
            # Retourner False pour propager l'exception
            return False
        
        print(f"   ✅ Ressource fermée proprement")
        return True
    
    def utiliser(self):
        if not self.ressource_ouverte:
            raise RuntimeError("Ressource non ouverte")
        print(f"   🔧 Utilisation de {self.nom}")
        return f"Données de {self.nom}"

# Test du gestionnaire de contexte
print("Test du gestionnaire de contexte :")

# Cas normal
print("\n1. Utilisation normale :")
try:
    with GestionnaireRessource("Base de données") as db:
        donnees = db.utiliser()
        print(f"   📊 Données récupérées : {donnees}")
except Exception as e:
    print(f"   ❌ Erreur : {e}")

# Cas avec erreur
print("\n2. Utilisation avec erreur :")
try:
    with GestionnaireRessource("Fichier réseau") as fichier:
        donnees = fichier.utiliser()
        raise ValueError("Erreur simulée pendant l'utilisation")
except Exception as e:
    print(f"   ❌ Erreur capturée : {e}")

print("\n🎉 Démonstration terminée ! La gestion d'erreurs rend vos programmes robustes et professionnels.")

#🎯 Points clés à retenir :
    #try-except : Structure de base pour capturer les erreurs
   # Types d'exceptions : ValueError, TypeError, IndexError, etc.
    #else : Exécuté si aucune erreur
    #finally : Toujours exécuté (nettoyage)
    #raise : Lever ses propres exceptions
    #Exceptions personnalisées : Créer ses propres classes d'erreur
    #Logging : Tracer les erreurs pour le debug
    #Bonnes pratiques : Être spécifique, ne pas ignorer, nettoyer
