print("************************************************")
print("*************calculadora************************")
print("************************************************")

while True:     
    print("")
    print("¿qué operación deseas realizar?")
    print("1.radicación")
    print("2.multiplicar")
    print("3.dividir")
    print("4.suma")
    print("5.resta")
    print("6.potencia")
    print("7.salir")
    print("**********************************")

    opcion = input("elige una opción:  ")

    if opcion == "1":
        num1 = input("ingresa el primer número")
        num1 = int(num1)
        num2 = input("ingresa el segundo número")
        num2 = int(num2)
        print("el resultado de la radicación es:" ,num1**(1/num2))

    if opcion == "2":
        num1 = input("ingresa el primer número")
        num1 = int(num1)
        num2 = input("ingresa el segundo número")
        num2 = int(num2)
        print("el resultado de la multiplicación es:" ,num1*num2)
 
    if opcion == "3":
        num1 = input("ingresa el primer número")
        num1 = int(num1)
        num2 = input("ingresa el segundo número")
        num2 = int(num2)
        print("el resultado de la división es:" ,num1/num2)

    if opcion == "4":
        num1 = input("ingresa el primer número")
        num1 = int(num1)
        num2 = input("ingresa el segundo número")
        num2 = int(num2)
        print("el resultado de la suma es:" ,num1+num2)

    if opcion == "5":
        num1 = input("ingresa el primer número")
        num1 = int(num1)
        num2 = input("ingresa el segundo número")
        num2 = int(num2)
        print("el resultado de la resta es:" ,num1-num2)

