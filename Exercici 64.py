def concatenar_llistes(llista1, llista2, connector):
    return [paraula1 + connector + paraula2 for paraula1, paraula2 in zip(llista1, llista2)]

# Prova de la funció
llista1 = ["sub", "supra"]
llista2 = ["campió", "campiona"]
print(concatenar_llistes(llista1, llista2, "-"))
