"""
Escriure un programa que converteixi els números binaris en enters.
"""

def bintodec(b):
    # Prec: Donat un número binari (en format cadena de text)
    # Post: Retorna el seu equivalent en enter
    return int(b, 2)

# Programa principal
binari = input("Introdueix un número binari: ")
print(bintodec(binari))
binari = input("Introdueix un número binari: ")
enter = int(binari, 2)
print("El número enter és:", enter)
