import random

# Création des personnages
guerrier = Personnage("Conan", 120, 15, 5)  # Plus de PV et de défense
mage = Personnage("Gandalf", 80, 20, 2)  # Plus de force, moins de défense

# Présentation
print(guerrier.se_presenter())
print(mage.se_presenter())
print("\n⚔️ QUE LE COMBAT COMMENCE ! ⚔️")

# Combat amélioré
tour = 1
while guerrier.est_vivant() and mage.est_vivant():
    print(f"\n--- Tour {tour} ---")
    
    # Le guerrier attaque
    guerrier.attaquer(mage)
    if not mage.est_vivant():
        break
        
    # Le mage a 30% de chance de se soigner au lieu d'attaquer
    if random.random() < 0.3 and mage.points_de_vie < mage.points_de_vie_max / 2:
        mage.soigner(15)
    else:
        mage.attaquer(guerrier)
        
    tour += 1

# Résultat
print("\n--- Fin du combat ---")
if guerrier.est_vivant():
    print(f"🏆 {guerrier.nom} remporte la victoire avec {guerrier.points_de_vie} PV restants !")
else:
    print(f"🏆 {mage.nom} remporte la victoire avec {mage.points_de_vie} PV restants !")