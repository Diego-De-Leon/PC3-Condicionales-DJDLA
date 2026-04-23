# Ejercicio9 - DJDLA
# Diego José De León Alvarado
# Programa para validar elegibilidad para bono - DJDLA

# Solicitamos el nombre del empleado - DJDLA
Nombre = input("Introduce tu nombre: ")
# Solicitamos la cantidad de proyectos completados - DJDLA
Proyectos = int(input("¿Cuantos proyectos completaste este año? "))
# Solicitamos la cantidad de cursos completados - DJDLA
Cursos = int(input("¿Cuantos cursos de formacion completaste este año? "))
# Solicitamos si recibio algun reconocimiento - DJDLA
Reconocimiento = input("¿Recibiste un reconocimiento oficial? (si/no): ").lower()

# Evaluamos si cumple con los requisitos del bono maximo - DJDLA
if Proyectos >= 5 and Cursos >= 3 and Reconocimiento == "si":
    print(Nombre, ", ¡Felicidades! Eres elegible para el bono maximo.")
# Evaluamos si cumple para un bono estandar - DJDLA
elif Proyectos >= 3 and Cursos >= 2:
    print(Nombre, ", Eres elegible para un bono estandar.")
# Evaluamos si al menos completo un proyecto - DJDLA
elif Proyectos >= 1:
    print(Nombre, ", Recibiras un bono de participacion.")
# Si no cumple con ninguno - DJDLA
else:
    print(Nombre, ", No calificas para bono este año. ¡Animo para la proxima!")
