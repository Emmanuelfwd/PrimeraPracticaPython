
nombre  = input("digite su nombre  ")

tamanho_nombre = len(nombre)

print ("Tu nombre tiene un total de  ", tamanho_nombre, " de caracteres")

def contarVocal(nombre):
    vocales = 'aeiouAEIOU'
    total = 0
    for vocal in vocales:
        total += nombre.count(vocal)
    return total

contarVocales = contarVocal(nombre)
print("Tu nombre tiene un total de  ", contarVocales, " vocales")






def saludar (inp1,inp2):
    return inp1 + inp2

saludo = saludar( "hola  bienvenido ", nombre)
print(saludo)




Edad = int(input("Digite su edad"))


if Edad < 13:
    print("La edad ingresada fue la de un niño")
elif (Edad >= 13 and Edad < 18):
    print("La edad ingresada corresponde a la de un Adolescente")
elif (Edad >= 18 and Edad < 60):
    print("La edad ingresada corresponde a la de un Adulto")
elif (Edad > 60):
    print("La edad ingresada corresponde a la de un Adulto")