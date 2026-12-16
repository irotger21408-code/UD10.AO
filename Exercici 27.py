# Ex27:
"""
Definir una funció paraula_mes_llarga() que donada una llista
de paraules, retorni la que té més caràcters.
Ex: paraula_mes_llarga([“Hola”, “Ramis”, “IES”, “Paraula”]),
ens retorni Paraula.
"""

def llegir_llista():
    # Prec: -
    # Post: Retorna una llista de paraules fins intro
    l = list()
    e = "a"
    while e != "":
        e = input("")
        if e != "":
            l.append(e)
    return l

def paraula_mes_llarga(l):
    # Prec: Donada una llista
    # Post: Retorna la paraula més llarga
    llarga = ""
    for e in l:
        if len(e) > len(llarga):
            llarga = e
    return llarga

# Programa principal
l = llegir_llista()
print("{}".format(paraula_mes_llarga(l)))
