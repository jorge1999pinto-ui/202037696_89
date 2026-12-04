
# ESCENARIO 3: Medidor de Flujo Ultrasónico TUF-2000M

modbus_tuf = {
    "0x01": {
        "unit": "m3/h",
        "multiplier": 0.1,
        "modbus_type": "Holding"
    },

    "0x03": {
        "unit": "m/s",
        "multiplier": 0.01,
        "modbus_type": "Input"
    },

    "0x09": {
        "unit": "m3",
        "multiplier": 1.0,
        "modbus_type": "Holding"
    }
}


# Mostrar los registros almacenados
for direccion, datos in modbus_tuf.items():
    print(f"\nDireccion: {direccion}")
    print(f"Unidad: {datos['unit']}")
    print(f"Multiplicador: {datos['multiplier']}")
    print(f"Tipo Modbus: {datos['modbus_type']}")
