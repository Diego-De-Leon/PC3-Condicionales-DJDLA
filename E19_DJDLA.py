# Ejercicio19 - DJDLA
# Diego José De León Alvarado

# Solicitamos la edad - DJDLA
Edad = int(input("Introduce tu edad: "))
# Decision del precio en funcion de la edad - DJDLA
if Edad < 4:
    Precio = 0
elif Edad <= 18:
    Precio = 4
else:
    Precio = 10
# Mostrar precio - DJDLA
print("El precio de la entrada es", Precio, "$.")