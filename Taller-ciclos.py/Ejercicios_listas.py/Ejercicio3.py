# 1. Base de datos ultra corta
tienda = {"Manzana": 2.5, "Banana": 1.8, "Naranja": 3.0, "Pera": 2.0, "Monster":5.0, "Agua":1.0, "Coca-cola":3.5}

while True:
    print("\nInventario:", tienda)
    accion = input("1:Ver/Editar, 2:Eliminar, 3:Salir -> ")

    if accion == "1":
        prod = input("Producto: ")
        # Si existe muestra precio, si no, pide precio para agregarlo
        if prod in tienda:
            print("Precio actual:", tienda[prod])
        
        nuevo_p = float(input("Nuevo/Mismo precio: "))
        tienda[prod] = nuevo_p  # Crea o actualiza en una sola línea

    elif accion == "2":
        prod = input("Producto a borrar: ")
        if prod in tienda: del tienda[prod]

    elif accion == "3":
        break