conductores_registrados = "Juan Pablo Christian Camilo Tatiana"

nombre_a_buscar = input("Ingrese el nombre del conductor a verificar: ")

encontrado = False

if nombre_a_buscar in conductores_registrados:
    encontrado = True

if encontrado == True:
    print("El conductor", nombre_a_buscar, "SÍ se encuentra en la lista.")
else:
    print("El conductor", nombre_a_buscar, "NO está registrado.")