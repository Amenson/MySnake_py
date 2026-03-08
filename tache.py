taches = []
def afficher_taches():
    """Affiche toutes les tâches"""
    if not taches:
        print("\n✓ Aucune tâche pour le moment.")
    else:
        print("\n=== MES TÂCHES ===")
        for i, tache in enumerate(taches, 1):
            print(f"{i}. {tache}")
def ajouter_tache():
    """Ajoute une nouvelle tâche"""
    nouvelle_tache = input("\nNouvelle tâche : ")
    taches.append(nouvelle_tache)
    print(f"✓ Tâche '{nouvelle_tache}' ajoutée !")