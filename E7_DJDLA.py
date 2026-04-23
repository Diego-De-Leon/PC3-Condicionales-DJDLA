# Ejercicio7 - DJDLA
# Diego José De León Alvarado
# Programa para asignar proyectos segun experiencia y especialidad - DJDLA
# Solicitamos los años de experiencia - DJDLA
Anios_experiencia = int(input("Introduce tus años de experiencia en programacion: "))
# Solicitamos el tipo de tecnologia preferida - DJDLA
Tecnologia = input("¿Prefieres trabajar en (backend/frontend/fullstack)? ").lower()
# Evaluamos si el desarrollador es senior (5 años o mas) - DJDLA
if Anios_experiencia >= 5:
    senior = True
else:
    senior = False
# Evaluamos la tecnologia y la experiencia para asignar proyecto - DJDLA
if Tecnologia == "backend" and senior:
    print("Proyecto asignado: Microservicios para banca digital.")
elif Tecnologia == "fronted" and senior:
    print("Proyecto asignado: Plataforma de ventas en tiempo real.")
elif Tecnologia == "fullstack" and senior:
    print("Proyecto asignado: Sistema ERP completo.")
elif Tecnologia == "backend" and not senior:
    print("Proyecto asignado: APIs basicas para e-comerce.")
elif Tecnologia == "fronted" and not senior:
    print("Proyecto asignado: Diseño de landing pages.")
elif Tecnologia == "fullstack" and not senior:
    print("Proyecto asignado: Modulo de autenticacion de usuarios.")
else:
    print("Error: Tecnologia ingresada no reconocida.")