def llista_a_diccionari(llista):
    diccionari = {}
    for index, valor in enumerate(llista):
        diccionari[valor] = index
    return diccionari

# Prova de la funció
elements = ["casa", "cotxe", "cadira", "taula"]
print(llista_a_diccionari(elements))
