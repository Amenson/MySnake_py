def lagrange(x_points, y_points, x):
    n = len(x_points)
    result = 0

    for i in range(n):
        term = y_points[i]
        
        for j in range(n):
            if j != i:
                term *= (x - x_points[j]) / (x_points[i] - x_points[j])
        
        result += term

    return result


# Exemple
x_points = [1, 2, 3]
y_points = [2, 3, 5]

x = 2.5
y = lagrange(x_points, y_points, x)

print("Valeur interpolée :", y)