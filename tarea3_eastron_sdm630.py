
# UNIVERSIDAD NACIONAL ABIERTA Y A DISTANCIA - UNAD
# Curso: Lenguajes Interpretados
# Tarea 3 - Escenario 4
# Analizador de Redes Electricas Eastron SDM630
# Estudiante: Alex Enrique Garcia Garcia

# Diccionario anidado corregido
power_sdm = {
    "0x00": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 250
    },
    "0x06": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 100
    },
    "0x46": {
        "phase": "System",
        "data_format": "Float32",
        "alarm_threshold": 52
    }
}

# Nombres asociados a las direcciones
nombres_registros = {
    "voltaje l1": "0x00",
    "corriente l1": "0x06",
    "frecuencia de red": "0x46"
}

# Control numerico de consultas
max_consultas = 5
contador = 0

print("========================================")
print(" SISTEMA DE CONSULTA - EASTRON SDM630")
print("========================================")
print("Registros disponibles:")
print("0x00 - Voltaje L1")
print("0x06 - Corriente L1")
print("0x46 - Frecuencia de red")

while contador < max_consultas:
    print("\nConsulta", contador + 1, "de", max_consultas)

    entrada = input(
        "Ingrese direccion hexadecimal o nombre: "
    ).strip().lower()

    # Identificar direccion o nombre del registro
    direccion = nombres_registros.get(
        entrada, entrada
    ).upper().replace("0X", "0x")

    # Consulta segura del diccionario
    registro = power_sdm.get(direccion)

    if registro is not None:
        print("\nCONSULTA EXITOSA")
        print("Direccion:", direccion)
        print("Fase:", registro.get("phase"))
        print("Formato:", registro.get("data_format"))
        print(
            "Umbral de alarma:",
            registro.get("alarm_threshold")
        )
    else:
        print("\nERROR CONTROLADO")
        print("Registro no encontrado.")
        print("Verifique la direccion o el nombre.")

    contador += 1

print("\nLimite de consultas alcanzado.")
print("Programa finalizado correctamente.")
