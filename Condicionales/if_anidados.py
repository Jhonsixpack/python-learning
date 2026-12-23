# Los if anidados son aquellos que se encuentran dentro de otro if. 
# Esto permite evaluar múltiples condiciones de manera jerárquica.


#EJEMPLO: Clasificación de un estudiante según su calificación y asistencia

calificacion = float(input("Ingrese la calificación del estudiante: "))
asistencia = int(input("Ingrese el porcentaje de asistencia del estudiante: "))

if calificacion < 0 or calificacion > 100:
    print("La calificación ingresada no es válida. Debe estar entre 0 y 20.")
elif calificacion >= 60:
    if asistencia >= 75:
        print("El estudiante aprueba.")
    else:
        print("El estudiante reprueba por falta de asistencia.")
else:
    if asistencia >= 75:
        print("El estudiante reprueba por calificación.")
    else:
        print("El estudiante reprueba por calificación y falta de asistencia.")