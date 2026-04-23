# Ejercicio12 - DJDLA
# Diego José De León Alvarado

# Guardamos la contraseña en una variable
Contrasena = "2DJDLA2"

# Solicitamos al usuario que ingrese la contraseña- DJDLA
Contrasena2 = str(input("Ingresa la contraseña: "))
# Verificamos si las contraseñas son iguales sin importar mayusculas o minusculas - DJDLA
if Contrasena2.upper() == Contrasena:
    print("Contraseña correcta, ¡¡Bienvenido!!")
    print("Contraseña: ", Contrasena)
    print("Contraseña ingresada: ", Contrasena2)
else:
    # Mostramos un mensaje de contraseña incorrecta
    print("Contraseña incorrecta, vuelve a intentarlo")

