# Ejercicio9 - DJDLA
# Diego José De León Alvarado
# Programa para clasificar un ticket de soporte - DJDLA

# Solicitamos el area del problema - DJDLA
Area = input("¿En que area es el problema? (software/hardware(red): ").lower()

# Solicitamos la gravedad del problema - DJDLA
Gravedad = input("¿Que tan grave es el problema? (alta/media(baja): ").lower()

# Clasificamos el ticket - DJDLA
if Area == "software" and Gravedad == "alta":
    print("Ticket: Prioridad critica. Escalar a desarrolladores senior.")
elif Area == "software" and Gravedad == "media":
    print("Ticket: Prioridad alta. Resolver en menos de 24 horas.")
elif Area == "hardware" and Gravedad == "alta":
    print("Ticket: Prioridad critica. Enviar equipo de reparacion.")
elif Area == "hardware" and Gravedad == "media":
    print("Ticket: Prioridad alta. Evaluacion remota.")
elif Area == "red" and Gravedad == "alta":
    print("Ticket: Prioridad critica. Escalar a administradores de red.")
elif Area == "red" and Gravedad == "media":
    print("Ticket: Prioridad alta. Diagnostico inmediato.")
else:
    print("Ticket: Prioridad normal. Programar revision en 48 horas.")