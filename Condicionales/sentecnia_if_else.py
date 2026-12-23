# La sentencia if-else es una estructura de control que permite ejecutar un bloque de código si se cumple 
# una condición, y otro bloque de código si no se cumple.

# SINTAXIS DE LA SENTENCIA IF-ELSE
# if condicion:
#     bloque de código si la condición es verdadera
# else:
#     bloque de código si la condición es falsa

if True == False:
    print("La condición es verdadera")
else: 
    print("La condición es falsa")

if True == True:
    print("La condición es verdadera")
else:
    print("La condición es falsa")


#EJEMPLO: VERIFICAR SI ALGUIEN ES MAYOR DE EDAD

edad = int(input("Ingrese su edad: "))

if edad >=18:
    print(f"Usted es mayor de edad, tiene {edad} años")
else:
    print(f"Usted es menor de edad, tiene {edad} años")

#EJEMPLO: VERIFICAR SI SE APROBO O REPROBO UN EXAMEN

nota = float(input("Ingrese la nota del examen: "))

if nota >= 10.5:
    print(f"Usted aprobo el examen con una nota de {nota}")
else:
    print(f"Usted reprobo el examen con una nota de {nota}")