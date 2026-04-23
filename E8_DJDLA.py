# Ejercicio8 - DJDLA
# Diego José De León Alvarado
# Programa para evaluar la seguridad de una contraseña
# Solicitamos la contraseña
Contrasena = input("Introduce una contraseña para evaluacion: ")

# Calculamos la longitud de la contraseña
Longitud = len(Contrasena)

# Verificamos si contiene numeros
Contiene_numeros = any(char.isdigit() for char in Contrasena)
# Verificamos si contiene mayusculas
Contiene_mayusculas = any(char.isupper() for char in Contrasena)

# Evaluamos la seguridad de la contraseña
if Longitud >= 12 and Contiene_numeros and Contiene_mayusculas:
    print("Contraseña fuerte.")
elif Longitud >= 8 and (Contiene_numeros or Contiene_mayusculas):
    print("Contraseña moderada. Recomendado mejorar.")
else:
    print("Contraseña debil. Cambiar inmediatamente.")
# Mostramos detalles
print("Longitud de la contraseña: ", Longitud)
print("¿Contiene numeros?:", Contiene_numeros)
print("¿Contiene mayusculas?: ", Contiene_mayusculas)