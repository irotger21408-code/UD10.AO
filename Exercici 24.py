Definir una funció crear_punts() que agafi una
llista de números i que pinti per pantalla tants
punts com el valor de cada número de la llista.
Entre els elements de la llista, hi ha d’haver un salt de línia. Ex: crear_punts([2,3,4]) mostri per pantalla el següent:
..
...
....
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

def crear_punts(l):
    # Prec: Donada una llista
    # Post: Imprimirà punts depenent del número de cada
    # element de la llista
    for e in l:
        print("{}".format('.' * e))

# Programa principal
l = llegir_llista()
crear_punts(l)
