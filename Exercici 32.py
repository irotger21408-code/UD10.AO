"""
Definir una funció mostrar_majors_que() que donada una tupla
de números enters, imprimeixi tots els superiors a un altre número
donat. Per provar que funciona bé, escriure un programa que permeti
introduir els valors enters de la tupla i ens digui tots els que són
majors de 18 anys.
"""

def llegir_llista():
    # Prec: -
    # Post: Retorna una llista d'enters fins intro
    l = list()
    e = "a"
    while e != "":
        e = input("")
        if e != "":
            l.append(int(e))
    return l

def mostrar_majors_que(t, num):
    # Prec: Donada una tupla de números enters
    # Post: Imprimirà els números de la tupla majors que num
    l = list()
    for e in t:
        if e > num:
            l.append(e)
    print(l)

# Programa principal
t = tuple(llegir_llista())
n = int(input("Número a comparar: "))
mostrar_majors_que(t, n)
# 1. Definim la funció
def mostrar_majors_que(tupla, limit):
    print(f"\nEls números superiors a {limit} són:")
    for numero in tupla:
        if numero > limit:
            print(numero)

llista_temporal = []
quants = int(input("Quants números vols introduir a la tupla? "))

for i in range(quants):
    valor = int(input(f"Introdueix el número {i + 1}: "))
    llista_temporal.append(valor)

tupla_edats = tuple(llista_temporal)
mostrar_majors_que(tupla_edats, 18)
