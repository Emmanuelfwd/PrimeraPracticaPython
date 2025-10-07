lista = []

while True: 
    dato = input("Introduce un dato (deja vacío para terminar): ")

    if not dato: 
        break

    lista.append(int(dato))

print(lista)


contadorPar = 0
contadorImpar = 0

for num in lista:
    if num % 2 == 0:
        contadorPar += 1
    else:
        contadorImpar += 1


print("Hubo un total de", contadorPar, "números pares")
print("Hubo un total de", contadorImpar, "números impares")