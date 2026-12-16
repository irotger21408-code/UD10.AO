comptador = 0

print("Números primers entre 1 i 100:")
for numero in range(2, 101):
    es_primer = True
    for divisor in range(2, numero):
        if numero % divisor == 0:
            es_primer = False
            break
    
    if es_primer:
        print(numero, end=" ")
        comptador += 1

print(f"\n\nEn total hi ha {comptador} números primers.")
