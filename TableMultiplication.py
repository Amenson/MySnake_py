print("Tables de multiplication de 1 à 6 :")
print("=" * 40)

for table in range(1, 7):
    print(f"\nTable de {table} :")
    for multiplicateur in range(1, 11):
        resultat = table * multiplicateur
        print(f"{table} × {multiplicateur} = {resultat}")