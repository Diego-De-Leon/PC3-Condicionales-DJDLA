# Ejercicio18 - DJDLA
# Diego José De León Alvarado

# Declaracion de variables - DJDLA
Bonificacion = 2400
Inaceptable = 0
Aceptable = 0.4
Meritorio = 0.6
Puntos = float(input("Introduce tu puntuacion: "))
# Clasificacion por niveles de rendimiento - DJDLA
if Puntos == Inaceptable:
    Nivel = "Inaceptable"
elif Puntos == Aceptable:
    Nivel = "Aceptable"
elif Puntos >= 0.6:
    Nivel = "Meritorio"
else:
    Nivel = ""
# Mostrar nivel de rendimiento - DJDLA
if Nivel == "":
    print("Esta puntuacion no es valida")
else:
    print("Tu nivel de rendimiento es %s" % Nivel)
    print("Te corresponde cobrar %.2f€" % (Puntos * Bonificacion))
