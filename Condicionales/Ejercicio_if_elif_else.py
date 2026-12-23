# EJEMPLO: VERIFICA EL TIPO DE CALIFICACIÓN OBTENIDA

# Si la nota es 18 o más, se imprime: "Calificación: AD (Logro destacado)".
# Si la nota es 14 o más pero menos de 18, se imprime: "Calificación: A (Logro esperado)".
# Si la nota es 11 o más pero menos de 14, se imprime: "Calificación: B (En proceso)".
# Si la nota es menos de 11, se imprime: "Calificación: C (En inicio)".


nota = int(input("Ingresa la nota obtenida: "))

if nota < 0 or nota > 20:
    print("La nota ingresada no es válida. Debe estar entre 0 y 20.")
elif nota >= 18:
    print("Calificación: AD (Logro destacado)")
elif nota >= 14:
    print("Calificación: A (Logro esperado)")
elif nota >= 11:
    print("Calificación: B (En proceso)")
else:
    print("Calificación: C (En inicio)")