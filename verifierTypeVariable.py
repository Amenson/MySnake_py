valeur = 123

if isinstance(valeur, str):
    print("C'est une chaîne de caractères")
    if valeur.isdigit():
        print("Elle contient uniquement des chiffres")
elif isinstance(valeur, int):
    print("C'est un nombre entier")