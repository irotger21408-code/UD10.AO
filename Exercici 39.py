paraula1 = input("Introdueix la primera paraula: ").lower()
paraula2 = input("Introdueix la segona paraula: ").lower()

if len(paraula1) < 3 or len(paraula2) < 3:
    print("Les paraules són massa curtes per comprovar si rimen.")
elif paraula1[-3:] == paraula2[-3:]:
    print("Les paraules rimen!")
elif paraula1[-2:] == paraula2[-2:]:
    print("Les paraules rimen un poc.")
else:
    print("Les paraules no rimen.")
