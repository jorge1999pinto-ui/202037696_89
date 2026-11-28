# ESCENARIO 2: Dosificación de Presión en Red de Gas Natural (Transductor XMLP010BC71F)
presion = 1.5  # Valor inicial de prueba en Bar

# Bucle de monitoreo limitado a 10 lecturas consecutivas
for lectura in range(10):
    print(f"--- Lectura {lectura + 1} | Presión actual: {presion:.2f} Bar ---")

    # Condición Crítica / Aborto
    if presion >= 6.0:
        print("CRÍTICO: Ruptura inminente. Abortar.")
        break

    # Evaluación de Rangos de Operación
    if presion < 2.0:
        print("Acción: Inyectando presión a la red")
        presion += 0.5
    elif 2.0 <= presion <= 4.5:
        print("Acción: Flujo nominal estabilizado")
        presion += 0.1
    else:
        print("Acción: Purga de emergencia abierta")
        presion -= 0.8