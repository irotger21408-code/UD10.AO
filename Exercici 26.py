def gran_llista(llista):
    mes_gran = llista[0]
    for numero in llista:
        if numero > mes_gran:
            mes_gran = numero
    return mes_gran

resultat = gran_llista([3, 4, 2, 3, 10])
print(resultat)
