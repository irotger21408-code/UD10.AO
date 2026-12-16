def llegir_fitxer(nom_fitxer):
    try:
        with open(nom_fitxer, "r", encoding="utf-8") as fitxer:
            contingut = fitxer.read()
            return contingut
    except FileNotFoundError:
        return f"Error: El fitxer '{nom_fitxer}' no existeix."
    except PermissionError:
        return f"Error: No tens permisos per obrir el fitxer '{nom_fitxer}'."
    except Exception as error:
        return f"S'ha produït un error inesperat en obrir el fitxer: {error}"

# Proves de la funció
print(llegir_fitxer("fitxer_inexistent.txt"))
print(llegir_fitxer("prova.txt"))
