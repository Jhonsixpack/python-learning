## EJERCICIO 1: Anidamiento de condicionales

##PROBLEMAS: Clasificación de un triangulo según sus lados.
#Equilátero: Todos sus lados son iguales.
#Isósceles: Dos lados son iguales.
#Escaleno: Todos sus lados son diferentes.
#Rectangulo: Cumple el teorema de Pitágoras.


lados1 = float(input("Ingrese el primer lado: "))
lados2 = float(input("Ingrese el segundo lado: "))
lados3 = float(input("Ingrese el tercer lado: "))

if lados1 == lados2 and lados2 == lados3:
    print(f"El triangulo es equilátero.")
else:
    if lados1 == lados2 or lados2 == lados3 or lados1 == lados3:
        print(f"El triangulo es isósceles.")
    else:
            print(f"El triangulo es escaleno.")

            if lados1 **2 + lados2 **2 == lados3 **2 or \
                lados1 **2 + lados3 **2 == lados2 **2 or \
                lados2 **2 + lados3 **2 == lados1 **2:
                print(f"El triangulo es rectángulo.")