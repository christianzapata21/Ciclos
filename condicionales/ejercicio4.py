# 1. Preguntar al sensor si está vacío
vacio = input("¿El tanque está vacío? (si/no): ")

if vacio == "si":
    print("Abriendo válvula... Llenando tanque.")
    
    # 2. Preguntar si ya se llenó
    lleno = input("¿Ya está lleno completamente? (si/no): ")
    
    if lleno == "si":
        print("Cerrar válvula de llenado.")
    else:
        print("Seguir llenando...")

# 3. Fin
print("Proceso terminado.")