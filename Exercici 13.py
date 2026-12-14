def menu():
    print("""
    Menú principal:
    1. Suma
    2. Resta
    3. Multiplicació
    4. Divisió
    """)
    opcio = int(input("Indiqui el número de la funció que vol executar:"))
    return opcio

# Programa principal

op =menu()
match(op):
    case 1:
        print("Operacions de suma: ")
    case 2:
        print("Operacions de resta: ")
    case 3:
        print("Operacions de multiplicació: ")
    case 4:
     print("Operacions de divisió: ")
    case _:
        print("En qualsevol altre cas")