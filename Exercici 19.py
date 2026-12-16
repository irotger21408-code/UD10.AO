# Programa principal
le = llegir_llista()
if len(le) > 0:
    suma_total = sumar_llista(le)
    mul = multiplicar_llista(le)
    print("La suma de la llista {} és {} i la multiplicació és {}".format(le, suma_total, mul))
else:
    print("La llista està buida.")
