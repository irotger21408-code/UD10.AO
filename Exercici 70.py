def dividir(dividend, divisor):
    try:
        resultat = dividend / divisor
        return resultat
    except ZeroDivisionError:
        return "Error: Estàs intentant dividir per zero!"

# Proves de la funció
print(dividir(10, 2))
print(dividir(10, 0))
