# 1. Programa activo y opciones
voto = input("Opciones de votación (A, M, N): ").upper()

# 2. Analizar letra seleccionada
if voto == "A":
    print("Usted ha votado por el partido AMARILLO.")
elif voto == "M":
    print("Usted ha votado por el partido MORADO.")
elif voto == "N":
    print("Usted ha votado por el partido NARANJA.")
else:
    print("Opción inválida.")

# 3. Finalizar votación
print("Finalizando votación para este usuario.")