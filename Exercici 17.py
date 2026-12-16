def longitud(n):
    return len(n)


# Programa principal
n = input("")
print("La longitud és {}".format(longitud(n)))

sortir = False
l = list()
while not sortir:
    x = input("")
    if x == '':
        sortir = True
    else:
        l.append(x)

print("La longitud de la llista és {}".format(longitud(l)))
def calcular_longitud(element):
    contador = 0
    for _ in element:
        contador += 1
    return contador
