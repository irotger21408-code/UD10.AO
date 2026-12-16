def index_paraula(llista, paraula):
    if paraula in llista:
        return llista.index(paraula)
    else:
        return -1

# Proves de la funció
paraules = ["albercoc", "cirera", "maduixa", "poma", "taronja"]

print("Índex de 'maduixa':", index_paraula(paraules, "maduixa"))  # Retorna 2
print("Índex de 'plàtan':", index_paraula(paraules, "plàtan"))    # Retorna -1
