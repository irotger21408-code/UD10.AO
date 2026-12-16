def lenp(frase):
    paraules = frase.split()
    longituds = list(map(len, paraules))
    return longituds

# Prova de la funció
resultat = lenp("Hola alumnes de Python")
print(resultat)
