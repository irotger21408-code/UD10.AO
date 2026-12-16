# Ex26
"""
Definir una funció gran_llista() que donada una llista
de número ens retorni el més gran.
Ex: gran_llista([3, 4, 2, 3, 10]), retorni 10.
"""

def llegir_llista():
    # Prec: -
    # Post: Retorna una llista d'enters fins intro
    l = list()
    e = "a"
    while e != "":
        e = input("")
        if e != "":
            l.append(int(e))
    return l

def gran_llista(l):
    # Prec: Donada una llista
    # Post: Retorna l'element més gran de la llista
    l.sort()
    return l[-1:]

# Programa principal
l = llegir_llista()
print("{}".format(gran_llista(l)))
def gran_llista(llista):
    mes_gran = llista[0]
    for numero in llista:
        if numero > mes_gran:
            mes_gran = numero
    return mes_gran

resultat = gran_llista([3, 4, 2, 3, 10])
print(resultat)
