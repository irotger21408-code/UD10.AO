def sumar(a,b):
    return a+b
def restar(a,b):
    return a-b
def multiplicar(a,b):
    return a*b
def dividir(a,b):
    return a/b

def canviar_base(numero, base_destí):
    decimal = int(valor, base_origen)
    
if base_destí == 2:
    return bin(decimal)[2:]
elif base destí == 8:
    return oct(decimal)[8:]
elif base destí == 10:
    return str(decimal)[10:]
elif base destí == 16:
    return hex(decimal)[16:].upper()

print("=== CALCULADORA BÀSICA ===")
print("1. Sumar")
print("2.Restar")
print("3.Multiplicar")
print("4.Dividir")
print("5.Canviar de Base")

opcio = input("Tria una opció (1-4): ")

num1 = float(input("Introdueix el primer número: "))
num2 = float(input("Introdueix el primer número: "))

if opcio == "1":
    print(f"Resultat: {sumar (num1, num2)}")
if opcio == "2":
    print(f"Resultat: {restar (num1, num2)}")
if opcio == "3":
    print(f"Resultat: {multiplicar (num1, num2)}")
if opcio == "4":
    print(f"Resultat: {dividir (num1, num2)}")
if opcio == "5":
    valor = input("Introdueix el número:")
    base_origen = int(input("Base d'origen (2, 8, 10, 16): "))
    base_desti = int(input("Base de destí (2, 8, 10, 16): "))
    print(f"Resultat:  {canviar_base(valor, base_origen, base destí)}")



