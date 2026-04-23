# Ejercicio16 - DJDLA
# Diego José De León Alvarado

# Solicitamos el nombre y el sexo - DJDLA
Nombre = input("¿Cómo te llamas? ")
Genero = input("¿Cuál es tu sexo (M o H)? ")
# Verificamos a que grupo pertenecera - DJDLA
if (Genero == "M" and Nombre.lower() < 'm') or (Genero == "H" and Nombre.lower() > 'n'):
    Grupo = "A"
else:
    Grupo = "B"
print("Tu grupo es " + Grupo)