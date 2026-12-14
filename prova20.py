l = list()
for i in range(10):
    l.append(int(input("Enter a number: ")))
suma = 0
l2 = list()
for i in range(0, 10, 2):
    suma = suma + l[i]
print(suma)