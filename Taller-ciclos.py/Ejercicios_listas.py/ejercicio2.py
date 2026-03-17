precio_por_kwh = 0.15

nombre = input("Ingrese el nombre del cliente: ")


consumo_texto = input("Ingrese el consumo en kWh: ")
consumo_kwh = float(consumo_texto)

costo_total = consumo_kwh * precio_por_kwh

print("--- Recibo de Energía ---")
print("Cliente:", nombre)
print("Consumo:", consumo_kwh, "kWh")
print("Total a pagar: $", costo_total)