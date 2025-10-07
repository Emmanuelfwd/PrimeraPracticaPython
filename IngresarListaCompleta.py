
entrada = input("Ingresa una lista de números separados por comas: ")


numeros = [int(num.strip()) for num in entrada.split(',')]

pares = 0
impares = 0


for numero in numeros:
    if numero % 2 == 0:
        pares += 1
    else:
        impares += 1


print("Números pares: " , pares)
print("Números impares: ", impares)