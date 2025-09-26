#Tecnicatura Universitaria en Programacion a Distancia
#Universidad Tecnoógica Nacional

#Trabajo de Integración de conceptos de Matemática y Programación 1
#Alumno: Dominguez Coria Daniel Nicolas, DNI: 35085946, Cohorte Agosto 2025, Comisión 4

    #Proyecto elegido: Conversión de números de decimal a binario y viceversa


#PROGRAMA PARA CONVERTIR DE DECIMAL A BINARIO Y VICEVESA
#Mensaje de bienvenida al iniciar el programa
print("Bienvenido al Conversor de números decimales a binario y/o de binario a decimal!")

continuar= True #funcion booleana para mantener activo o finalizar el bucle 

while continuar: #bucle por si el usuario desea repetir la operación
    #Solicitamos al usuario que ingrese que operacion quiere realizar
    print("A continuacion ingresa 1 o 2 segun la operacion que quieras realizar")
    print("1. Decimal a Binario, 2. Binario a Decimal")
    opcion = input("Elige tu opción (1 o 2): ")

    if opcion == "1": #si el usuario ingresa 1 
        #CONVERSION DE DECIMAL A BINARIO
        # inicializamos la variable donde el usuario introduce el numero decimal como cadena
        numero_decimal =  (input("Ingrese un numero decimal: "))
        #Validación: 
        if numero_decimal.isdigit(): #condicion que comprueba si se ingresan numeros positivos enteros
            numero_decimal_int = int(numero_decimal) #convierte el numero ingresado en un entero
            #guarda el valor original ingresado
            #variable vacía para acumular los restos y formar el numero en base2
            binario = ""  
            # una condicion adicional por si el valor ingresado es 0 
            if numero_decimal_int == 0:
                binario = "0"
            else:
                #bucle while que realiza las iteraciones necesarias hasta que la división de 0
                while numero_decimal_int > 0:
                    resto = numero_decimal_int % 2     # resto de la división con función módulo
                    binario = str(resto) + binario     # se convierte a cadena y se agrega a la izquierda
                    numero_decimal_int //= 2           # obtiene el cociente para seguir dividiendo

            #una vez finalizado el bucle imprimimos el resultado obtenido por pantalla 
            print(f"El número {numero_decimal} en binario es: {binario}")
        else:
            print("Número inválido: debes ingresar únicamente números enteros positivos.")

    elif opcion == "2":
        #CONVERSION DE BINARIO A DECIMAL
        # inicializamos la variable donde el usuario introduce el numero binario, lo ingresamos como cadena
        numero_binario = (input("Ingrese un numero binario: "))
        #Validación:
        binario_valido= True #usamos una variable booleana
        for digito in numero_binario:     #analiza el numero valor ingresado
            if digito not in ("0","1"):   #el ciclo recorre cada digito y comprueba si posee un valor diferente a 0 y 1
                binario_valido = False    #cambia el valor del booleano a False
                break # finaliza el ciclo (no es una buena práctica pero es funcional para el caso)
        # si el booleano es True
        if binario_valido and numero_binario != "": #agregamos otra condicion para asegurarnos de que la variable no esté vacia
            # inicializamos dos variables y les asignamos un valor inicial igual a 0
            decimal = 0    # esta variable acumulará el numero decimal formado
            potencia = 0  # esta variable acumula el valor de la potencia para cada iteración
            for digito in numero_binario [::-1]:    # recorremos de derecha a izquierda
                # multiplica por su potencia el digito más a la derecha, luego lo suma
                decimal += int(digito) * (2 ** potencia) # int(digito) convierte el digito en un entero
                potencia += 1 # eleva en uno el valor de la potencia para la proxima iteracion

            #una vez finalizado el bucle imprimimos el resultado obtenido por pantalla 
            print(f"El número {numero_binario} en decimal es: {decimal}")
        else:  # si se ingresó un valor que contenga valores distintos a 0 y 1
            print("Número inválido: solo se permiten dígitos 0 o 1.")
    
    else: #por si se ingresa un valor distinto a 1 o 2
        print("Valor ingresado inválido! Solo se permite ingresar 1 o 2 segun la operacion que desee realizar")
    #Una vez realizada la operación se consulta al usuario si desea repetir o finalizar 
    finalizar= (input("Deseas realizar otra operacion? (1 para continuar o cualquier otra tecla para finalizar): "))
    if finalizar == "1": #si el usuario ingresa 1 
        continuar = True #la variable booleana sigue siendo True y el bucle se repite
    else:                 #si ingresa cualquier otra tecla
        continuar = False #la variable booleana cambia a False y el bucle finaliza
print("programa finalizado!") #Mensaje de finalizacion del programa
#fin del progama