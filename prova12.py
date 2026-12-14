l=list()
l.append(3)
l.extend([1, 3, 5])
print (l)
m = list()
m.extend([2, 4, 6])
l.insert(2,20)
l[len(l)-2:]=[4,4]
print (l) 
x = [1, 2, 3, 4, 5]
del x[0]
print (x)
x.remove(0)  
print(x)
x.pop()
print(x)

y = [1, 2, 3, 4, 5, 6, 7, 8, 9, 11]
suma = y[0]+y[1]+y[2]
if suma in y:
if 6 in y:
    for i, e in enumerate(y):
        if e==suma:
            y[i]=2000
else:
    print("No hi ès")
print(y)

y = [1, 2, 3, 4, 5, 6, 7, 8, 9, 11]
sumap, sumas = 0
for i,e in enumerate:
    if e%2==1:
        suma = suma + e
    else:
        sumap=sumap+e
    print("La suma dels parells és {} i dels senars és {}".format(sumap, sumas))
      
    if sumap in y:
        y.remove(sumap)
    if sumas in y:
        y.remove(sumas)

print (y)