# Ejercicio3 - DJDLA
# Diego José De León Alvarado

# Solicitamos el Monto de la compra - DJDLA
Monto = float(input("Ingresa el total de tu compra: "))

# Verificamos si segun el monto recibira algun descuento - DJDLA
if Monto > 500:
    Descuento = Monto * 0.20
    print("Has resivido un descuento del 20% ")
    print("Tu total ahora es: ", Descuento)
elif Monto > 300:
    Descuento = Monto * 0.15
    print("Has resivido un descuento del 15% ")
    print("Tu total ahora es: ", Descuento)
elif Monto > 100:
    Descuento = Monto * 0.10
    print("Has resivido un descuento del 10% ")
    print("Tu total ahora es: ", Descuento)
else:
    print("Tu total es de: ", Monto)