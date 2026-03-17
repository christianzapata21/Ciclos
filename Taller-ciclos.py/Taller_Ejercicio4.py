# 1. Reloj enchufado
print("Reloj conectado.")

# 2. ¿Son las 6:00am?
hora = input("¿Son las 6:00am? (si/no): ")

if hora == "si":
    # 3. Prender el reloj (Alarma)
    print("¡ALERTA! El reloj se ha encendido.")
    
    # 4. Verificar tecla o esperar 60s
    tecla = input("¿Presionas 'desactivar alarma'? (si/no): ")
    
    if tecla == "si":
        print("Alarma desactivada.")
    else:
        print("Pasaron 60 segundos. Apagado automático.")
        print("Repetir alarma en 5 minutos.")

# 5. Esperar el nuevo dia
print("Esperando el nuevo día...")
