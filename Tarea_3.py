# ESCENARIO 2: Diccionario anidado de registros del sensor MPU6050
registro_mpu = {
    "0x3B": {
        "register_name": "ACCEL_XOUT_H",
        "bit_mask": "0xFF",
        "sampling_rate": 1000,
    },
    "0x3D": {
        "register_name": "ACCEL_YOUT_L",
        "bit_mask": "0xE0",
        "sampling_rate": 1000,
    },
    "0x6B": {
        "register_name": "PWR_MGMT_1",
        "bit_mask": "0x40",
        "sampling_rate": 100,
    },
}

MAX_CONSULTAS = 5
contador = 0

while contador < MAX_CONSULTAS:
    consulta = input("\nIngrese la dirección hex del registro (ej. 0x3B) o 'salir': ").strip()
    if consulta.lower() == "salir":
        break

    contador += 1
    datos = registro_mpu.get(consulta)

    if datos:
        print("REGISTRO ENCONTRADO")
        print(f"  Nombre: {datos['register_name']}")
        print(f"  Máscara de bits: {datos['bit_mask']}")
        print(f"  Frecuencia de muestreo: {datos['sampling_rate']} Hz")
    else:
        print("Error controlado: registro no encontrado. Verifique la dirección ingresada.")

    print(f"Consultas realizadas: {contador}/{MAX_CONSULTAS}")