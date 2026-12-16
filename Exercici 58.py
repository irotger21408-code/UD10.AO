def elements_parells(llista):
    for i in range(0, len(llista), 2):
        print(llista[i])

# Prova de la funció
paraules = ["Hola", "Ramis", "IES", "Python", "Programació", "Maó"]
elements_parells(paraules)
