tentatives = 0
max_tentatives = 3

while tentatives < max_tentatives:
    mot_de_passe = input("Entrez votre mot de passe : ")
    tentatives += 1
    
    if mot_de_passe == "secret123":
        print("✅ Connexion réussie !")
        break
    else:
        print(f"❌ Mot de passe incorrect. Tentative {tentatives}/{max_tentatives}")
        
        if tentatives == max_tentatives:
            print("🔒 Compte bloqué après 3 tentatives")
        else:
            continue

print("Fin du programme")