import random

print("🎯 Jeu de devinette !")
print("J'ai choisi un nombre entre 1 et 100")

nombre_secret = random.randint(1, 100)
tentatives = 0
max_tentatives = 7

while tentatives < max_tentatives:
    try:
        proposition = int(input(f"\nTentative {tentatives + 1}/{max_tentatives} - Votre nombre : "))
        tentatives += 1
        
        if proposition == nombre_secret:
            print(f"🎉 Bravo ! Vous avez trouvé en {tentatives} tentative(s) !")
            break
        elif proposition < nombre_secret:
            print("📈 Trop petit !")
        else:
            print("📉 Trop grand !")
            
        # Indices supplémentaires
        if tentatives == max_tentatives // 2:
            if nombre_secret % 2 == 0:
                print("💡 Indice : le nombre est pair")
            else:
                print("💡 Indice : le nombre est impair")
                
    except ValueError:
        print("❌ Veuillez entrer un nombre entier")
        continue

else:
    print(f"😞 Perdu ! Le nombre était {nombre_secret}")

print("Merci d'avoir joué !")