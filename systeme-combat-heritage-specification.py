# Système de combat avancé avec héritage
import random
import time

class Personnage:
    """Classe de base pour tous les personnages du jeu"""
    
    def __init__(self, nom, points_de_vie, force, defense=0, mana=0):
        self.nom = nom
        self.points_de_vie = points_de_vie
        self.points_de_vie_max = points_de_vie
        self.force = force
        self.defense = defense
        self.mana = mana
        self.mana_max = mana
        self.niveau = 1
        self.experience = 0
        self.statut = "normal"
        
        print(f"⚔️ {self.nom} entre dans l'arène !")
    
    def __str__(self):
        return f"{self.nom} (Niv.{self.niveau}) - PV: {self.points_de_vie}/{self.points_de_vie_max}, Force: {self.force}, Défense: {self.defense}"
    
    def attaquer(self, cible):
        """Attaque de base"""
        if self.statut == "étourdi":
            print(f"{self.nom} est étourdi et ne peut pas attaquer !")
            return
            
        degats_base = self.force
        variation = random.uniform(0.9, 1.1)
        degats = int(degats_base * variation)
        
        if random.random() < 0.1:  # 10% de chance de critique
            degats = int(degats * 1.5)
            print(f"💥 COUP CRITIQUE ! {self.nom} attaque {cible.nom} et inflige {degats} points de dégâts !")
        else:
            print(f"⚔️ {self.nom} attaque {cible.nom} et inflige {degats} points de dégâts !")
            
        cible.recevoir_degats(degats)
    
    def recevoir_degats(self, degats):
        """Reçoit des dégâts en tenant compte de la défense"""
        degats_reduits = max(1, degats - self.defense)
        self.points_de_vie -= degats_reduits
        
        if self.points_de_vie <= 0:
            self.points_de_vie = 0
            print(f"💀 {self.nom} est vaincu !")
        else:
            print(f"🩸 {self.nom} perd {degats_reduits} PV ({self.points_de_vie}/{self.points_de_vie_max} PV restants)")
    
    def soigner(self, montant):
        """Récupère des points de vie"""
        avant = self.points_de_vie
        self.points_de_vie = min(self.points_de_vie + montant, self.points_de_vie_max)
        soin_reel = self.points_de_vie - avant
        if soin_reel > 0:
            print(f"❤️ {self.nom} récupère {soin_reel} PV ({self.points_de_vie}/{self.points_de_vie_max} PV)")
    
    def est_vivant(self):
        return self.points_de_vie > 0
    
    def gagner_experience(self, xp):
        """Gagne de l'expérience et peut monter de niveau"""
        self.experience += xp
        print(f"✨ {self.nom} gagne {xp} points d'expérience !")
        
        while self.experience >= self.niveau * 100:
            self.experience -= self.niveau * 100
            self.niveau += 1
            self.monter_niveau()
    
    def monter_niveau(self):
        """Montée de niveau de base"""
        bonus_pv = 10
        bonus_force = 2
        
        self.points_de_vie_max += bonus_pv
        self.points_de_vie += bonus_pv
        self.force += bonus_force
        
        print(f"🎉 {self.nom} monte au niveau {self.niveau} !")
        print(f"   +{bonus_pv} PV max, +{bonus_force} Force")
    
    def capacite_speciale(self, cible):
        """Capacité spéciale de base"""
        print(f"{self.nom} n'a pas de capacité spéciale définie.")

class Guerrier(Personnage):
    """Classe Guerrier - Spécialisé dans le combat au corps à corps"""
    
    def __init__(self, nom):
        super().__init__(
            nom=nom,
            points_de_vie=150,
            force=18,
            defense=8,
            mana=20
        )
        self.rage = 0
        self.classe = "Guerrier"
        print(f"🛡️ {self.nom} le Guerrier se prépare au combat !")
    
    def attaquer(self, cible):
        """Attaque du guerrier avec mécanisme de rage"""
        super().attaquer(cible)
        
        if random.random() < 0.3:  # 30% de chance
            self.rage = min(self.rage + 1, 5)
            print(f"🔥 {self.nom} gagne en rage ! (Rage: {self.rage}/5)")
    
    def capacite_speciale(self, cible):
        """Frappe Héroïque"""
        if self.rage < 2:
            print(f"❌ {self.nom} n'a pas assez de rage ! (Rage: {self.rage}/5)")
            return
        
        self.rage -= 2
        degats = int(self.force * 2.5)
        
        print(f"⚡ FRAPPE HÉROÏQUE ! {self.nom} déchaîne sa rage !")
        print(f"💥 {self.nom} inflige {degats} points de dégâts à {cible.nom} !")
        
        cible.recevoir_degats(degats)
    
    def monter_niveau(self):
        """Montée de niveau spécialisée pour le guerrier"""
        super().monter_niveau()
        bonus_defense = 3
        self.defense += bonus_defense
        print(f"   🛡️ +{bonus_defense} Défense (spécialisation Guerrier)")

class Mage(Personnage):
    """Classe Mage - Spécialisé dans la magie"""
    
    def __init__(self, nom):
        super().__init__(
            nom=nom,
            points_de_vie=80,
            force=10,
            defense=3,
            mana=100
        )
        self.sorts_connus = ["Boule de Feu", "Soin", "Bouclier Magique"]
        self.classe = "Mage"
        print(f"🔮 {self.nom} le Mage maîtrise les arts mystiques !")
    
    def attaquer(self, cible):
        """Attaque magique du mage"""
        if self.mana < 15:
            print(f"💫 {self.nom} n'a plus assez de mana ! Attaque physique de base...")
            super().attaquer(cible)
            return
        
        self.mana -= 15
        degats_magiques = self.force + random.randint(10, 20)
        
        if random.random() < 0.15:  # 15% de chance de critique magique
            degats_magiques = int(degats_magiques * 2)
            print(f"✨ SORT CRITIQUE ! {self.nom} lance une Boule de Feu dévastatrice !")
        else:
            print(f"🔥 {self.nom} lance une Boule de Feu !")
            
        print(f"💥 {cible.nom} subit {degats_magiques} points de dégâts magiques !")
        cible.recevoir_degats(degats_magiques)
    
    def capacite_speciale(self, cible):
        """Sort de Soin"""
        if self.mana < 25:
            print(f"❌ {self.nom} n'a pas assez de mana pour lancer un sort de soin !")
            return
        
        self.mana -= 25
        soin = random.randint(30, 50)
        
        print(f"✨ LUMIÈRE DIVINE ! {self.nom} invoque un sort de guérison !")
        self.soigner(soin)
    
    def regenerer_mana(self):
        """Régénère du mana"""
        regen = min(20, self.mana_max - self.mana)
        self.mana += regen
        if regen > 0:
            print(f"💙 {self.nom} régénère {regen} points de mana ({self.mana}/{self.mana_max})")
    
    def monter_niveau(self):
        """Montée de niveau spécialisée pour le mage"""
        super().monter_niveau()
        bonus_mana = 20
        self.mana_max += bonus_mana
        self.mana += bonus_mana
        print(f"   💙 +{bonus_mana} Mana max (spécialisation Mage)")

class Archer(Personnage):
    """Classe Archer - Spécialisé dans les attaques à distance"""
    
    def __init__(self, nom):
        super().__init__(
            nom=nom,
            points_de_vie=100,
            force=15,
            defense=5,
            mana=50
        )
        self.fleches = 30
        self.precision = 85
        self.classe = "Archer"
        print(f"🏹 {self.nom} l'Archer bande son arc !")
    
    def attaquer(self, cible):
        """Attaque à distance avec arc"""
        if self.fleches <= 0:
            print(f"🏹 {self.nom} n'a plus de flèches ! Attaque au corps à corps...")
            degats = int(self.force * 0.6)
            print(f"🗡️ {self.nom} attaque {cible.nom} au corps à corps pour {degats} dégâts !")
            cible.recevoir_degats(degats)
            return
        
        self.fleches -= 1
        
        if random.randint(1, 100) > self.precision:
            print(f"🎯 {self.nom} rate sa cible ! (Flèches restantes: {self.fleches})")
            return
        
        degats = self.force + random.randint(5, 15)
        
        if random.random() < 0.2:  # 20% de chance de tir critique
            degats = int(degats * 2.2)
            print(f"🎯 TIR PARFAIT ! {self.nom} vise un point vital !")
        else:
            print(f"🏹 {self.nom} décoche une flèche précise !")
            
        print(f"💥 {cible.nom} reçoit {degats} points de dégâts ! (Flèches: {self.fleches})")
        cible.recevoir_degats(degats)
    
    def capacite_speciale(self, cible):
        """Tir Multiple"""
        if self.fleches < 3:
            print(f"❌ {self.nom} n'a pas assez de flèches pour un tir multiple ! (Flèches: {self.fleches})")
            return
        
        if self.mana < 20:
            print(f"❌ {self.nom} n'a pas assez de mana pour se concentrer !")
            return
        
        self.fleches -= 3
        self.mana -= 20
        
        print(f"🏹 TIR MULTIPLE ! {self.nom} décoche trois flèches simultanément !")
        
        for i in range(3):
            if random.randint(1, 100) <= self.precision:
                degats = int(self.force * 0.8) + random.randint(3, 8)
                print(f"  → Flèche {i+1}: {degats} dégâts !")
                cible.recevoir_degats(degats)
            else:
                print(f"  → Flèche {i+1}: ratée !")
        
        print(f"🎯 Flèches restantes: {self.fleches}")
    
    def monter_niveau(self):
        """Montée de niveau spécialisée pour l'archer"""
        super().monter_niveau()
        self.precision = min(95, self.precision + 2)
        self.fleches = min(30, self.fleches + 5)
        print(f"   🎯 +2% Précision, +5 Flèches (spécialisation Archer)")

# Classe héritée avancée
class Paladin(Guerrier):
    """Paladin - Guerrier avec capacités de soin"""
    
    def __init__(self, nom):
        super().__init__(nom)
        self.mana = 60
        self.classe = "Paladin"
        print(f"✨ {self.nom} le Paladin rayonne de lumière divine !")
    
    def capacite_speciale(self, cible):
        """Soin Divin ou Frappe Héroïque"""
        if self.mana >= 30 and self.points_de_vie < self.points_de_vie_max * 0.5:
            # Priorité au soin si PV bas
            self.mana -= 30
            soin = 40
            print(f"✨ SOIN DIVIN ! {self.nom} canalise la lumière !")
            self.soigner(soin)
        else:
            # Utilise la capacité du guerrier
            super().capacite_speciale(cible)

def combat_automatique(personnage1, personnage2):
    """Combat automatique entre deux personnages"""
    print(f"\n⚔️ COMBAT : {personnage1.nom} VS {personnage2.nom} ⚔️")
    print(f"   {personnage1.classe} contre {personnage2.classe}")
    
    tour = 1
    while personnage1.est_vivant() and personnage2.est_vivant() and tour <= 15:
        print(f"\n--- Tour {tour} ---")
        
        # Personnage 1 attaque
        if random.random() < 0.3:  # 30% chance d'utiliser capacité spéciale
            personnage1.capacite_speciale(personnage2)
        else:
            personnage1.attaquer(personnage2)
        
        if not personnage2.est_vivant():
            break
        
        time.sleep(0.5)  # Pause pour la lisibilité
        
        # Personnage 2 attaque
        if random.random() < 0.3:
            personnage2.capacite_speciale(personnage1)
        else:
            personnage2.attaquer(personnage1)
        
        # Régénération de mana pour les mages
        if hasattr(personnage1, 'regenerer_mana') and random.random() < 0.2:
            personnage1.regenerer_mana()
        if hasattr(personnage2, 'regenerer_mana') and random.random() < 0.2:
            personnage2.regenerer_mana()
        
        tour += 1
        time.sleep(0.3)
    
    # Résultat
    if tour > 15:
        print("\n⏰ Combat trop long ! Match nul !")
        return None
    elif personnage1.est_vivant():
        print(f"\n🏆 {personnage1.nom} ({personnage1.classe}) remporte la victoire !")
        personnage1.gagner_experience(50)
        return personnage1
    else:
        print(f"\n🏆 {personnage2.nom} ({personnage2.classe}) remporte la victoire !")
        personnage2.gagner_experience(50)
        return personnage2

def tournoi_des_champions():
    """Tournoi entre différentes classes"""
    print("\n" + "="*60)
    print("🏆 TOURNOI DES CHAMPIONS - HÉRITAGE EN ACTION 🏆")
    print("="*60)
    
    # Création des combattants
    guerrier = Guerrier("Thorgar")
    mage = Mage("Elindra")
    archer = Archer("Legolas")
    paladin = Paladin("Arthas")
    
    combattants = [guerrier, mage, archer, paladin]
    
    # Présentation
    print("\n🎭 PRÉSENTATION DES COMBATTANTS :")
    for combattant in combattants:
        print(f"\n{combattant}")
        print(f"   Classe: {combattant.classe}")
        if hasattr(combattant, 'mana') and combattant.mana > 0:
            print(f"   Mana: {combattant.mana}/{combattant.mana_max}")
        if hasattr(combattant, 'rage'):
            print(f"   Rage: {combattant.rage}/5")
        if hasattr(combattant, 'fleches'):
            print(f"   Flèches: {combattant.fleches}/30")
    
    # Demi-finales
    print("\n" + "="*40)
    print("🥊 DEMI-FINALES")
    print("="*40)
    
    # Combat 1
    finaliste1 = combat_automatique(guerrier, mage)
    if finaliste1:
        finaliste1.soigner(30)  # Récupération partielle
    
    # Combat 2
    finaliste2 = combat_automatique(archer, paladin)
    if finaliste2:
        finaliste2.soigner(30)
    
    # Finale
    if finaliste1 and finaliste2:
        print("\n" + "="*40)
        print("🏆 GRANDE FINALE")
        print("="*40)
        
        champion = combat_automatique(finaliste1, finaliste2)
        
        if champion:
            print(f"\n🎉 {champion.nom} le {champion.classe} est le CHAMPION du tournoi !")
            champion.gagner_experience(100)
    else:
        print("\n❌ Impossible d'organiser la finale !")

# Démonstration des concepts d'héritage
def demonstration_heritage():
    """Démontre les concepts d'héritage"""
    print("\n📚 DÉMONSTRATION DE L'HÉRITAGE")
    print("="*50)
    
    # Création d'instances
    personnages = [
        Guerrier("Conan"),
        Mage("Gandalf"),
        Archer("Robin"),
        Paladin("Uther")
    ]
    
    print("\n1. Polymorphisme - Même interface, comportements différents :")
    for p in personnages:
        print(f"\n{p.nom} ({p.classe}) :")
        # Tous ont la méthode attaquer, mais implémentée différemment
        dummy_target = Personnage("Cible", 100, 1)
        p.attaquer(dummy_target)
    
    print("\n2. Héritage des attributs et méthodes :")
    for p in personnages:
        print(f"{p.nom} hérite de Personnage : {isinstance(p, Personnage)}")
        print(f"   Peut utiliser est_vivant() : {p.est_vivant()}")
        print(f"   A des attributs de base : PV={p.points_de_vie}, Force={p.force}")
    
    print("\n3. Spécialisation - Attributs uniques par classe :")
    for p in personnages:
        if hasattr(p, 'rage'):
            print(f"{p.nom} a de la rage : {p.rage}")
        if hasattr(p, 'mana'):
            print(f"{p.nom} a du mana : {p.mana}")
        if hasattr(p, 'fleches'):
            print(f"{p.nom} a des flèches : {p.fleches}")

# Exécution des démonstrations
if __name__ == "__main__":
    print("🎮 SYSTÈME DE COMBAT AVEC HÉRITAGE")
    print("Choisissez une démonstration :")
    print("1. Démonstration des concepts d'héritage")
    print("2. Combat simple entre deux personnages")
    print("3. Tournoi complet des champions")
    
    # Pour la démo, on lance la démonstration des concepts
    demonstration_heritage()
    
    print("\n" + "="*60)
    print("🎯 L'héritage permet de :")
    print("   ✅ Réutiliser le code de la classe mère")
    print("   ✅ Spécialiser le comportement dans les sous-classes")
    print("   ✅ Traiter différents objets de manière uniforme (polymorphisme)")
    print("   ✅ Organiser le code de manière hiérarchique")
    print("="*60)