# VERIFICAR SI UN NÚMERO ES DIVISIBLE ENTRE 2, 3 Y 5

numero = float(input("Ingrese un número: "))

if numero % 2 == 0:
    print(f"El número {numero} es divisible entre 2")
if numero % 3 == 0:
    print(f"El número {numero} es divisible entre 3")
if numero % 5 == 0:
    print(f"El número {numero} es divisible entre 5")