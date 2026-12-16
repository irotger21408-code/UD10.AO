def elimina_duplicats(llista):
    nova_llista = []
    for element in llista:
        if element not in nova_llista:
            nova_llista.append(element)
    return nova_llista

# Prova de la funció
llista_amb_repetits = [1, 2, 2, 3, 4, 3, 5, 1]
print(elimina_duplicats(llista_amb_repetits))
