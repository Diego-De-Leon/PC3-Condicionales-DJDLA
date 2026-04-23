# Ejercicio6 - DJDLA
# Diego José De León Alvarado
# Programa para diagnostico rapido de computadora
# Solicitamos al usuario si la computadora enciende
Encendido = input("¿La computadora enciende? (si/no): ")

# Solicitamos si escucha algun pitido al encender
Pitido = input("¿Escuchas algun pitido al encender? (si/no): ")

# Solicitamos si el monitor muestra imagen
Imagen = input("¿El monitor muestra imagen? (si/no): ")

# Evaluamos si la computadora no enciende
if Encendido == "no":
    print("Diagnostico: Verificar conexion electrica o fuente de poder.")
# Si enciende
else:
    # Evaluamos si hay pitidos
    if Pitido == "si":
        print("Diagnostico: Problema de hardware detectado (memoria RAM, tarjeta madre).")
    else:
    # Evaluamos si hay imagen
        if Imagen == "no":
            print("Diagnostico: Revisar conexion dle monitor o tarjeta de video.")
        else:
            print("Diagnostico: La computadora parece encender correctamente.")