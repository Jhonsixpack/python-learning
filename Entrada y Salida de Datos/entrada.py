# ENTRADA DE DATOS

# EJEMPLO DE USO DE input() 

texto = input()
print(texto)

# SOLICITAR EL NOMBRE DEL USUARIO
nombre = input("Ingrese su nombre: ")
edad = int(input("Ingrese su edad: "))

## CONVERSIÓN DE DATOS
# Convertir la edad a entero
#  edad = int(edad)

print(f"Su nombre es: {nombre} y la edad es: {edad}")
print(f"El tipo de nombre es: {type(nombre)}")
print(f"El tipo de edad es: {type(edad)}")


#EJEMPLO, CALCULE EL ÁREA DE UN TRINAGULO

#FORMULA: A = (b * h) / 2

base = float(input("Ingrese la base del triángulo: "))
altura = float(input("Ingrese la altura del triángulo: "))

area = (base * altura) / 2

print(f"El area del triangulo es: {area:.3f}")