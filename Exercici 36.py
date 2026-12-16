def es_de_traspas(any):
    if (any % 4 == 0 and any % 100 != 0) or (any % 400 == 0):
        return True
    else:
        return False

print("2024 és de traspàs?", es_de_traspas(2024))  
print("1900 és de traspàs?", es_de_traspas(1900))  
print("2000 és de traspàs?", es_de_traspas(2000))  
print("2026 és de traspàs?", es_de_traspas(2026))  

