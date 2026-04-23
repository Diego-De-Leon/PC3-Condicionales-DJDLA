# Ejercicio15 - DJDLA
# Diego José De León Alvarado

# Solicitamos años y ingresos
Edad = int(input("Ingresa tu edad: "))
Ingresos = float(input("Ingresa tus ingresos mensuales: "))

# Verificamos si tiene que tributar o no
if Edad > 16 and Ingresos >= 1000:
    print("Tienes que tributar")
else:
    print("No tienes que tributar")