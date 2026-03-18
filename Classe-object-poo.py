# Jeu de combat textuel avec classes Python
import random
import time

class Personnage:
    def __init__(self, nom, points_de_vie, force, defense=0):
        self.nom = nom
        self.points_de_vie = points_de_vie
        self.points_de_vie_max = points_de_vie
        self.force = force
        self.defense = defense
        self.niveau = 1
        print(f"{self.nom} entre dans l'arène !")
    
    def __str__(self):
        return f"{self.nom} (Niv.{self.niveau}) - PV: {self.points_de_vie}/{self.points_de_vie_max}, Force: {self.force}, Défense: {self.defense}"
    
    def se_presenter(self):
        return f"Je suis {self.nom} (Niv.{self.niveau}), j'ai {self.points_de_vie}/{self.points_de_vie_max} PV, {self.force} de force et {self.defense} de défense."
    
    def attaquer(self, cible):
        # Ajout d'un facteur aléatoire aux dégâts
        degats_base = self.force
        facteur_critique = random.random()
        
        if facteur_critique > 0.8:  # 20% de chance de coup critique
            degats = int(degats_base * 1.5)
            print(f"🔥 COUP CRITIQUE ! {self.nom} attaque {cible.nom} et inflige {degats} points de dégâts !")
        else:
            # Variation aléatoire des dégâts entre 90% et 110% de la force
            variation = random.uniform(0.9, 1.1)
            degats = int(degats_base * variation)
            print(f"{self.nom} attaque {cible.nom} et inflige {degats} points de dégâts !")
            
        cible.recevoir_degats(degats)
    
    def recevoir_degats(self, degats):
        # La défense réduit les dégâts reçus
        degats_reduits = max(1, degats - self.defense)  # Au moins 1 point de dégât
        self.points_de_vie -= degats_reduits
        
        if self.points_de_vie <= 0:
            self.points_de_vie = 0
            print(f"☠️ {self.nom} est vaincu !")
        else:
            print(f"{self.nom} perd {degats_reduits} PV et a maintenant {self.points_de_vie} points de vie.")
    
    def est_vivant(self):
        return self.points_de_vie > 0
        
    def soigner(self, montant):
        # Méthode pour se soigner
        avant = self.points_de_vie
        self.points_de_vie = min(self.points_de_vie + montant, self.points_de_vie_max)
        soin_reel = self.points_de_vie - avant
        print(f"❤️ {self.nom} récupère {soin_reel} points de vie ! ({self.points_de_vie}/{self.points_de_vie_max} PV)")
    
    def capacite_speciale(self, cible):
        # Capacité unique selon le personnage
        if "Guerrier" in self.nom:
            degats = self.force * 2
            print(f"🔥 FRAPPE HÉROÏQUE ! {self.nom} inflige {degats} points de dégâts à {cible.nom} !")
            cible.recevoir_degats(degats)
        elif "Mage" in self.nom:
            soin = self.force + 10
            print(f"✨ LUMIÈRE DIVINE ! {self.nom} récupère {soin} points de vie !")
            self.soigner(soin)
        elif "Archer" in self.nom:
            # Attaque double
            print(f"🏹 TIR DOUBLE ! {self.nom} décoche deux flèches !")
            for _ in range(2):
                degats = int(self.force * 0.7)
                print(f"→ {self.nom} inflige {degats} points de dégâts à {cible.nom} !")
                cible.recevoir_degats(degats)
        else:
            print(f"{self.nom} n'a pas de capacité spéciale.")

# Simulation d'un combat
def simuler_combat():
    # Création des personnages
    guerrier = Personnage("Guerrier Thorgar", 120, 15, 5)
    mage = Personnage("Mage Elindra", 80, 20, 2)
    
    # Présentation
    print("\n" + "=" * 40)
    print(guerrier.se_presenter())
    print(mage.se_presenter())
    print("=" * 40)
    print("\n⚔️ QUE LE COMBAT COMMENCE ! ⚔️")
    
    # Combat
    tour = 1
    while guerrier.est_vivant() and mage.est_vivant():
        print(f"\n--- Tour {tour} ---")
        time.sleep(1)  # Pause pour rendre le combat plus lisible
        
        # Le guerrier attaque
        if random.random() < 0.2 and tour > 2:  # 20% de chance d'utiliser la capacité spéciale après le tour 2
            guerrier.capacite_speciale(mage)
        else:
            guerrier.attaquer(mage)
            
        if not mage.est_vivant():
            break
            
        time.sleep(1)  # Pause
        
        # Le mage a 30% de chance de se soigner si ses PV sont bas
        if random.random() < 0.3 and mage.points_de_vie < mage.points_de_vie_max / 2:
            mage.soigner(15)
        # 20% de chance d'utiliser la capacité spéciale après le tour 2
        elif random.random() < 0.2 and tour > 2:
            mage.capacite_speciale(guerrier)
        else:
            mage.attaquer(guerrier)
            
        tour += 1
        time.sleep(0.5)  # Pause
    
    # Résultat
    print("\n" + "=" * 40)
    print("--- Fin du combat ---")
    if guerrier.est_vivant():
        print(f"🏆 {guerrier.nom} remporte la victoire avec {guerrier.points_de_vie} PV restants !")
    else:
        print(f"🏆 {mage.nom} remporte la victoire avec {mage.points_de_vie} PV restants !")
    print("=" * 40)

# Pour exécuter la simulation
# simuler_combat()

# Exemple d'utilisation de la classe Personnage
if __name__ == "__main__":
    # Création d'un personnage
    hero = Personnage("Aventurier", 100, 10, 3)
    print(hero)  # Utilise la méthode __str__
    
    # Création d'un ennemi
    gobelin = Personnage("Gobelin", 50, 8, 1)
    
    # Combat simple
    hero.attaquer(gobelin)
    gobelin.attaquer(hero)
    
    # Utilisation de la méthode soigner
    hero.soigner(20)