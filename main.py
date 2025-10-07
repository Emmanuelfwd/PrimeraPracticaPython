menu = 0

while True:

    menu = int(input("""Por favor Digite 
                     1- Ingresar una lista completa. 
                     2- Promedios.
                     3- Ingresar por valor.
                     4- Otros. 
                     5- Salir.  """))
    if menu == 1 :
        import IngresarListaCompleta
    elif menu == 2: 
        import Promedios
    elif menu == 3:
        import Listas
    elif menu == 4:
        import Ejercisios
    elif menu == 5:
        break
    else:
        print("caracter no valido")












