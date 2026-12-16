# Ex 15
def gran(x, y):
    if x > y:
        return x
    else:
        return y


# Programa principal
a = int(input("Intro un número: "))
b = int(input("Intro el segon número: "))
print("El major de {} i {} és {}".format(a, b, gran(a, b)))
