def elevar_potencia(potencia):
    return [x ** potencia for x in range(10)]

# Proves de la funció (quadrat i cub)
print("Quadrat (potència 2):", elevar_potencia(2))
print("Cub (potència 3):", elevar_potencia(3))
