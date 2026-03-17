x = 0
y = 0

# Bloque de movimiento (repetir manualmente según sea necesario)
dado = int(input("Dado: "))
if dado == 1: x += 1
elif dado == 2: y -= 1
elif dado == 3: x -= 1
elif dado == 4: y += 1
print("Posición:", x, ",", y)

# Repetir el bloque anterior 9 veces más para completar los 10 lanzamientos.

print("FINAL:", x, ",", y)