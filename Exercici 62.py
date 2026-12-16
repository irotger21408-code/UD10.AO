from functools import reduce

def Passar_a_Numero(llista):
    return reduce(lambda x, y: x * 10 + y, llista)

# Prova de la funció
resultat = Passar_a_Numero([3, 4, 1, 5])
print(resultat)
