# Ex25
"""
Definir una funció que utilitzi crear_punts()
i dibuixi una imatge per la pantalla.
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

def imatge():
    # Prec:
    # Post: Fa la imatge que vols utilitzant crear_punts()
    l = llegir_llista()
    l2 = llegir_llista()
    crear_punts(l)
    crear_punts(l2)

# Programa principal
imatge()
def crear_punts(llista):
    for numero in llista:
        print("." * numero)

def dibuixar_imatge():
    imatge = [1, 2, 3, 4, 5, 4, 3, 2, 1]
    crear_punts(imatge)

dibuixar_imatge()
