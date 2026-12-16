import random

# 1. Funció de l'exercici anterior
def hi_ha_duplicats(llista):
    if len(llista) != len(set(llista)):
        return True
    else:
        return False

# 2. Nova funció per generar els 20 números aleatoris
def llista_20_elements():
    llista = []
    for i in range(20):
        numero = random.randint(1, 100)
        llista.append(numero)
    return llista

# 3. Programa principal per provar-ho tot
numeros_aleatoris = llista_20_elements()
print("Llista generada:", numeros_aleatoris)
print("Hi ha duplicats?", hi_ha_duplicats(numeros_aleatoris))
