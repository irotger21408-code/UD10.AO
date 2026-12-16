def crear_punts(llista):
    for numero in llista:
        print("." * numero)

def dibuixar_imatge():
    imatge = [1, 2, 3, 4, 5, 4, 3, 2, 1]
    crear_punts(imatge)

dibuixar_imatge()
