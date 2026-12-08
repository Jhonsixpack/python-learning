# EJERCICIO: CONVERTIR SEGUNDOS A HORAS, MINUTOS Y SEGUNDOS 

#Solicitar al usuario que ingrese una cantidad de segundos 

total_segundos = int(input("Ingrese la cantidad de segundos: "))

# Convertir los segundos a minutos enteros

minutos_enteros = total_segundos // 60

# Calcular la cantidad de segundos restantes

segundos_restantes = total_segundos - minutos_enteros * 60

# Calcular el número de horas enteras 

horas_enteras = minutos_enteros // 60

# Calcular la cantidad de minutos restantes

minutos_restantes = minutos_enteros - horas_enteras * 60

print(f"{total_segundos} segundos son equivalente a {horas_enteras} horas, {minutos_restantes} minutos y {segundos_restantes} segundos")

