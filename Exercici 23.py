# Ex23
"""
Definir una funció crear_repetits() que agafi un
número enter i un caràcter i retorni el caràcter multiplicat pel número enter.
Ex: crear_repetits(5, “a”), retorni “aaaaa”
"""

def crear_repetits(repeticions, caracter):
    # Prec: Passar dos valors, número de repeticions i el caràcter
    # Post: Retorna el caràcter repetit el número de repeticions
    return caracter * repeticions

# Programa principal
a = int(input("Intro un número: "))
c = input("Intro un caràcter: ")
print(crear_repetits(a, c))
