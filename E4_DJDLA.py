# Ejercicio4 - DJDLA
# Diego José De León Alvarado

# Solicitamos la estatura de la persona - DJDLA
Altura = float(input("Ingresa tu altura: "))

# Verificamos si puede o no subir a la atraccion - DJDLA
if Altura >= 1.30:
    print("Puedes ingresar ¡Pasala bien!")
elif Altura >= 1.20:
    print("Puedes ingresar pero solo con un acompañante")
else:
    print("Lamentablemente no puedes subir")
