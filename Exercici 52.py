def crear_llista_fitxer(nom_fitxer):
    with open(nom_fitxer, "r", encoding="utf-8") as fitxer:
        contingut = fitxer.read()
        llista_paraules = contingut.split()
    return llista_paraules

# Prova de la funció (assegura't que el fitxer existeixi a la mateixa carpeta)
paraules = crear_llista_fitxer("prova.txt")
print(paraules)
