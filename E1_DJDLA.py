# Ejercicio1 - DJDLA
# Diego José De León Alvarado

# Solicitamos la temperatura - DJDLA
print("Termometro digital")
temperatura = float(input("Ingresa la temperatura: "))

# Condicion para mostrar un mensaje dependiendo de la temperatura ingresada - DJDLA
if temperatura >= 35:
    print("Alerta: Calor extremo")
elif temperatura >= 26:
    print("Hace calor")
elif temperatura >= 16:
    print("Clima agradable")
elif temperatura >= 6:
    print("Hace frio")
else:
    print("Alerta: frio extremo")
