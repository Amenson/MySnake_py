while True:
    print("\n--- MENU ---")
    print("1. Afficher les tâches")
    print("2. Ajouter une tâche")
    print("3. Quitter")
    
    choix = input("\nChoix : ")
    
    if choix == "1":
        afficher_taches()
    elif choix == "2":
        ajouter_tache()
    elif choix == "3":
        print("\nÀ bientôt !")
        break
    else:
        print("\n⊠ Choix invalide !")
