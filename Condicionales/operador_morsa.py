#El operador morsa es un operador condicional que se utiliza para asignar 
#un valor a una variable en función de una condición. Su sintaxis es la siguiente:

#variable = valor_si_condicion_verdadera if condicion else valor_si_condicion_falsa

if (num := 10) > 5:
    print(f"El número {num} es mayor que 5.")


#Ejemplo: Comprobar longitud de una cadena de carateres.

cadena = "Hola mundo"
logitud = len(cadena)

if (logitud := len(cadena)) > 0:
    print(f"La cadena tiene {logitud} caracteres.")
else:
    print("La cadena está vacía.")
