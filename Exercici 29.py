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

