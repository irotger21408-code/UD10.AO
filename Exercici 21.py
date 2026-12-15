def es_palindrom(paraula):
    paraula_neta = paraula.lower().strip()
    return paraula_neta == paraula_neta[::-1]


paraula = input("Introdueix una paraula: ")

if es_palindrom(paraula):
    print(f"'{paraula}' és un palíndrom!")
else:
    print(f"'{paraula}' no és un palíndrom.")

