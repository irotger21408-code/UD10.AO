# Ex 20
"""
Definir una funció invertir() que calculi la inversa
d’una cadena. Ex: invertir(“Soc del Ramis”) hauria de
tornar la cadena “simaR led coS”.
"""

def invertir(a):
    # Prec: Donada una cadena de caràcters
    # Post: Ens retorna la inversa de la cadena
    return a[::-1]

def palindrom(a):
    # Prec: Donada una cadena de caràcters
    # Post: Ens retorna True si ho és i False si no ho és
    if a == a[::-1]:
        return True
    else:
        return False

# Programa principal
c = input("")
print(invertir(c))
d = input("")
if palindrom(d):
    print("La cadena {} és palíndrom!".format(d))
else:
    print("La cadena {} no és palíndrom!".format(d))
