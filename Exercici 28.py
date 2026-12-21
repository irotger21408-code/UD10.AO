"""
Definir una funció filtrar_paraules() que donada una llista de paraules
i un número x, retorni totes les paraules que tingui més d’x-caràcters.
"""

def llegir_llista():
    # Prec: -
    # Post: Retorna una llista de cadenes fins intro
    l = list()
    e = "a"
    while e != "":
        e = input("")
        if e != "":
            l.append(e)
    return l

def filtrar_paraules(llista, longitud):
    # Prec: Donada una llista i una longitud
    # Post: Retorna una llista amb les paraules que tinguin més de longitud-caràcters
    l = list()
    for e in llista:
        if len(e) > longitud:
            l.append(e)
    return l

# Programa principal
llistap = llegir_llista()
longitud = int(input("Introdueix la longitud que vols cercar: "))
print(filtrar_paraules(llistap, longitud))
