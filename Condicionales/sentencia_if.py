
# Las condicionales nos permiten ejecutar un bloque de código u otro dependiendo de si una condición
# es veradera o falsa.

# Sintaxis de la sentencia if
# if condicion:
#     bloque de código


if True == False:
    print("La condicion es verdadera")
print("Fin de la sentencia")

#----------------------------------

if True == True:
    print("La condicion es verdadera")
print("Fin de la sentencia")

#EJEMPLO DE USO DE LA SENTENCIA IF
# Verificar si un número es positivo, negativo o cero

numero = int(input("Ingrese un número: "))

if numero > 0:
    print(f"El numero {numero} es positivo")
if numero < 0:
    print(f"El numero {numero} es negativo")
if numero == 0:
    print(f"El numero {numero} es cero")