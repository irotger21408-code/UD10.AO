def coincideix_index(llista):
    comptador = 0
    for index, valor in enumerate(llista):
        if index == valor:
            comptador += 1
    return comptador

# Prova de la funció
numeros = [0, 2, 3, 3, 4]
print(coincideix_index(numeros))
