# Ejercicio20 - DJDLA
# Diego José De León Alvarado

# Presentación del menú con los tipos de pizza - DJDLA
print("Bienvenido a la pizzeria Bella Napoli.\nTipos de pizza\n\t1- Vegetariana\n\t2- No vegetariana\n")
Tipo = input("Introduce el número correspondiente al tipo de pizza que quieres:")
# Decisión sobre el tipo de pizza - DJDLA
if Tipo == "1":
    # Pizzas vegetarianas - DJDLA
    print("Ingredientes de pizzas vegetarianas\n\t 1- Pimiento\n\t2- Tofu\n")
    Ingrediente = input("Introduce el ingrediente que deseas: ")
    print("Pizza vegetariana con mozzarella, tomate y ", end="")
    if Ingrediente == "1":
        print("pimiento")
    else:
        print("tofu")
else:
    # Pizzas no vegetarianas - DJDLA
    print("Ingredientes de pizzas no vegetarianas\n\t1- Peperoni\n\t2- Jamón\n\t3- Salmón\n")
    Ingrediente = input("Introduce el ingrediente que deseas: ")
    print("Pizza no vegetarina con mozarrella, tomate y ", end="")
    if Ingrediente == "1":
        print("peperoni")
    elif Ingrediente == "2":
        print("jamón")
    else:
        print("salmón")

