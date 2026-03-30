import math

def racine_carree(A, tolerance=1e-12, max_iter=20):
    """
   
        A          : nombre positif dont on veut la racine carrée
        tolerance  : précision souhaitée (erreur sur A - x²)
        max_iter   : nombre maximum d'itérations
    
    
    """
    if A < 0:
        raise ValueError("A doit être positif")
    if A == 0:
        return 0.0

    # Première approximation : plus grand entier dont le carré ≤ A
    x = int(math.sqrt(A))
    if x * x > A:          # cas rare
        x -= 1

    print(f"{'Itération':>10} {'Approximation x':>25} {'Erreur (A - x²)':>20}")
    print("-" * 60)
    print(f"{0:10d} {x:25.15f} {A - x*x:20.2e}")

    for k in range(1, max_iter + 1):
        x_new = 0.5 * (x + A / x)          # formule principale
        
        erreur = abs(A - x_new * x_new)
        
        print(f"{k:10d} {x_new:25.15f} {erreur:20.2e}")
        
        if erreur < tolerance:
            print(f"\nConvergence atteinte en {k} itérations !")
            return x_new
        
        x = x_new

    print("\nNombre maximum d'itérations atteint.")
    return x


# ====================== Exemple d'utilisation ======================

if __name__ == "__main__":
    A = 5.0
    print(f"Calcul de la racine carrée de {A}\n")
    
    resultat = racine_carree(A, tolerance=1e-14)
    
    print(f"\nRésultat final : √{A} ≈ {resultat}")
    print(f"Valeur de référence (math.sqrt) : {math.sqrt(A)}")
    print(f"Différence : {abs(resultat - math.sqrt(A)):.2e}")