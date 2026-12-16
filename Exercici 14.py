def menu_principal():
    opcio = 0
    while opcio < 1 or opcio > 4:
        opcio = int(input(""" Elegeixi una opció:
1. Calculadora decimal
2. Calculadora real(floats)
3. Canvis de base
4. Sortir \n"""))
        if opcio > 0 and opcio < 5:
            return opcio
        else:
            print("L'opcio seleccionada no és correcte, torni-ho a provar!!\n")


def menu_calculadora():
    opcio = 0
    while opcio < 1 or opcio > 5:
        opcio = int(input("""Elegeixi una opció:
1. Suma
2. Resta
3. Multiplicació
4. Divisió
5. Sortir
"""))
        if opcio > 0 and opcio < 6:
            return opcio
        else:
            print("L'opcio seleccionada no és correcte, torni-ho a provar!!\n")


def calculadora(opcio, conjunt):
    if conjunt == 1:
        a = int(input("Introdueixi el primer número: "))
        b = int(input("Introdueixi el segon número: "))
    else:
        a = float(input("Introdueixi el primer número: "))
        b = float(input("Introdueixi el segon número: "))
    match opcio:
        case 1:
            # Suma
            print("Estic fent la suma! \n")
            c = a + b
            print("El resultat de sumar {} + {} és {}".format(a, b, c))
        case 2:
            # Resta
            print("Estic fent la resta! \n")
            c = a - b
            print("El resultat de restar {} - {} és {}".format(a, b, c))
        case 3:
            # Multiplicacio
            print("Estic fent la multiplicació! \n")
            c = a * b
            print("El resultat de multiplicar {} * {} és {}".format(a, b, c))
        case 4:
            # Divisió
            print("Estic fent la divisió! \n")
            c = a // b
            print("El resultat de dividir {} / {} és {}".format(a, b, c))
        case _:
            print("Gràcies, fins aviat! \n")


def canvis_de_base():
    print("Calculadora de canvis de base: ")


# Programa Principal
op = 1
while op != 0:
    op = menu_principal()
    if op == 1:
        # Calculadora decimal
        print("Estic passant per la calculadora decimal! \n")
        calculadora(menu_calculadora(), 1)
    elif op == 2:
        # Calculadora real
        print("Estic passant per la calculadora real! \n")
        calculadora(menu_calculadora(), 2)
    elif op == 3:
        # Canvis de base
        print("Estic passant per la calculadora de canvis de base! \n")
        canvis_de_base()
    else:
        print("Gràcies per utilitzar la meva calculadora, fins un altre dia! \n")
        op = 0
def menu_principal():
opcio=0
while opcio<1 or opcio>4:
opcio = int(input(""" Elegeixi una opció:
1. Calculadora decimal
2. Calculadora real(floats)
3. Canvis de base
4. Sortir \n"""))
if opcio>0 and opcio<5:
return opcio
else:
print("L'opcio seleccionada no és correcte, torni-ho a provar!!\n")
def menu_calculadora():
opcio=0
while opcio<1 or opcio>5:
opcio=int(input("""Elegeixi una opció:
1. Suma
2. Resta
3. Multiplicació
4. Divisió
5. Sortir
"""))
if opcio>0 and opcio<6:
return opcio
else:
print("L'opcio seleccionada no és correcte, torni-ho a provar!!\n")

def calculadora(opcio, conjunt):
if conjunt==1:
a = int(input("Introdueixi el primer número: "))
b = int(input("Introdueixi el segon número: "))
else:
a = float(input("Introdueixi el primer número: "))
b = float(input("Introdueixi el segon número: "))
match(opcio):
case 1:
#Suma
print("Estic fent la suma! \n")
c = a + b
print("El resultat de sumar {} + {} és {}".format(a, b, c))
case 2:
#Resta
print("Estic fent la resta! \n")
c = a - b
print("El resultat de restar {} - {} és {}".format(a, b, c))
case 3:
# Multiplicacio
print("Estic fent la multiplicació! \n")
c = a * b
print("El resultat de multiplicar {} * {} és {}".format(a, b, c))
case 4:
# Divisió
print("Estic fent la divisió! \n")
c = a // b
print("El resultat de dividir {} / {} és {}".format(a, b, c))
case _:
print("Gràcies, fins aviat! \n")

def canvis_de_base():
print("Calculadora de canvis de base: ")

# Programa Principal
op = 1
while op!=0:
op = menu_principal()
if op==1:
# Calculadora decimal
print("Estic passant per la calculadora decimal! \n")
calculadora(menu_calculadora(),1)
elif op==2:
# Calculadora real
print("Estic passant per la calculadora real! \n")
calculadora(menu_calculadora(),2)
elif op==3:
# Canvis de base
print("Estic passant per la calculadora de canvis de base! \n")
canvis_de_base()
else:
print("Gràcies per utilitzar la meva calculadora, fins un altre dia! \n")
op=0
