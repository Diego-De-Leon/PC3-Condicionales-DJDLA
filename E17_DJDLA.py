# Ejercicio17 - DJDLA
# Diego José De León Alvarado
# Solicitamos al usuario por su renta - DJDLA
Renta = float(input("¿Cual es tu renta anual? "))
# Condicional para determinar el tipo impositivo dependiendo la renta - DJDLA
if Renta < 10000:
    Tipo = 5
elif Renta < 20000:
    Tipo = 15
elif Renta < 35000:
    Tipo = 20
elif Renta < 60000:
    Tipo = 30
else:
    Tipo = 45

# Mostrar por pantalla el producto de la renta por el tipo impositivo - DJDLA
print("Tienes que pagar ", Renta * Tipo / 100, "$", sep='')