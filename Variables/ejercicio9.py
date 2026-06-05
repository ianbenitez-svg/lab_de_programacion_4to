nombre= (input("ingrese su nombre:"))
momentodeldia= (input("ingrese en que momento del dia esta mañana/tarde/noche:"))
if momentodeldia =="mañana":
    print("¡Buen dia!", nombre)
elif momentodeldia == "tarde":
    print("¡Buenas tardes!,", nombre)
else:
    print("¡Buenas noches!,", nombre)