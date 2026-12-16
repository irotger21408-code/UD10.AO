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
