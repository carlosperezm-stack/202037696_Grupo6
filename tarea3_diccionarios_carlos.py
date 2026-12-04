registro_mpu = {
    "0x3B": {
        "register_name": "ACCEL_XOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000
    },
    "0x3D": {
        "register_name": "ACCEL_YOUT_H",
        "bit_mask": 0xE0,
        "sampling_rate": 1000
    },
    "0x6B": {
        "register_name": "PWR_MGMT_1",
        "bit_mask": 0x00,
        "sampling_rate": 100
    }
}

# PARA QUE  SE PUEDA IMPRIMIR EN CONSOLA
MAX_INTENTOS = 3
intentos = 0

print("=== SISTEMA DE CONSULTA DE REGISTROS MPU6050 ===")

while intentos < MAX_INTENTOS:
    direccion = input("\nIngrese la dirección hexadecimal (ejemplo: 0x3B): ").strip()

    # Consulta segura mediante el método .get()
    registro = registro_mpu.get(direccion)

    if registro:
        print(f"\n[Éxito] Registro encontrado para la dirección {direccion}:")
        print(f"  - Nombre de Registro: {registro.get('register_name')}")
        print(f"  - Máscara de Bits:    {hex(registro.get('bit_mask'))}")
        print(f"  - Tasa de Muestreo:   {registro.get('sampling_rate')} Hz")
        break
    else:
        intentos += 1
        print(f"[Error] La dirección '{direccion}' no existe en el mapa de memoria.")
        print(f"Intentos restantes: {MAX_INTENTOS - intentos}")

if intentos == MAX_INTENTOS:
    print("\n[Alerta] Se ha alcanzado el límite máximo de consultas fallidas. Operación cancelada.")
