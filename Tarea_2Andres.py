
# ESCENARIO 4: Control de flujo en destiladora de bioetanol

caudal = float(input("Ingrese el caudal inicial en L/min: "))

for ciclo in range(50):
    print(f"\nCiclo de control: {ciclo + 1}")
    print(f"Caudal medido: {caudal:.1f} L/min")

    if caudal > 25:
        print("VALIDACIÓN: Lote descartado por turbulencia")
        break

    elif caudal < 12:
        print("Ajuste: Abriendo electroválvula de entrada")
        caudal += 1.5

    elif 12 <= caudal <= 18:
        print("Ajuste: Caudal de destilación en zona óptima")
        caudal += 0.1

    else:
        print("Ajuste: Cerrando compuerta por exceso de flujo")
        caudal -= 2.0
