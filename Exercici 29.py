"""
Definir una funció que donada una cadena,
avaluï quantes lletres majúscules hi ha.
Prova-la amb diferents exemples.
"""

def num_majuscules(c):
    # Prec: Donada una cadena de caràcters
    # Post: Retorna tots els caràcters en majúscules
    l = list()
    for e in c:
        if e == e.upper():
            l.append(e)
    return l

# Programa principal
c = input()
print(num_majuscules(c))
def comptar_majuscules(cadena):
    comptador = 0
    for lletra in cadena:
        if lletra.isupper():
            comptador = comptador + 1
    return comptador

print(comptar_majuscules("Hola Mon"))
print(comptar_majuscules("IES Joan Ramis i Ramis"))
print(comptar_majuscules("tot en minuscules"))
print(comptar_majuscules("PYTHON 2026!"))

