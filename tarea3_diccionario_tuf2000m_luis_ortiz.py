"""Consulta del mapa lógico de registros del medidor TUF-2000M.

Escenario 3 de la Tarea 3. Los valores proceden del anexo académico
utilizado en el trabajo
"""

import unicodedata

MODBUS_TUF = {
    "0x01": {
        "unit": "m3/h",
        "multiplier": 0.1,
        "modbus_type": "Holding",
    },
    "0x03": {
        "unit": "m/s",
        "multiplier": 0.01,
        "modbus_type": "Input",
    },
    "0x09": {
        "unit": "m3",
        "multiplier": 1.0,
        "modbus_type": "Holding",
    },
}

NOMBRES = {
    "0x01": "Caudal instantáneo",
    "0x03": "Velocidad del fluido",
    "0x09": "Totalizador positivo",
}

MAX_CONSULTAS = 5


def normalizar(texto):
    """Normaliza texto: minúsculas, sin tildes ni espacios sobrantes."""
    texto = unicodedata.normalize("NFD", texto.strip().lower())
    texto_sin_tildes = "".join(
        caracter
        for caracter in texto
        if unicodedata.category(caracter) != "Mn"
    )
    return " ".join(texto_sin_tildes.split())


def resolver_direccion(entrada):
    """Resuelve una dirección hexadecimal o el nombre de una variable."""
    entrada_normalizada = normalizar(entrada)

    if entrada_normalizada.startswith("0x"):
        return "0x" + entrada_normalizada[2:].zfill(2).upper()

    nombres_normalizados = {
        normalizar(nombre): direccion
        for direccion, nombre in NOMBRES.items()
    }
    return nombres_normalizados.get(entrada_normalizada)


def consultar(entrada):
    """Devuelve los parámetros del registro o un mensaje de inexistencia."""
    direccion = resolver_direccion(entrada)
    registro = MODBUS_TUF.get(direccion)

    if registro is None:
        return [f"[!] '{entrada.strip()}' no existe en el mapa de registros."]

    return [
        f"Registro: {direccion} ({NOMBRES.get(direccion, 'Sin nombre')})",
        f"unit: {registro.get('unit', 'N/D')}",
        f"multiplier: {registro.get('multiplier', 'N/D')}",
        f"modbus_type: {registro.get('modbus_type', 'N/D')}",
    ]


def main():
    """Permite realizar hasta cinco consultas por ejecución."""
    print("=== Mapa de registros TUF-2000M (Escenario 3) ===")
    for direccion, nombre in NOMBRES.items():
        print(f"{direccion} -> {nombre}")

    print(f"Máximo de consultas: {MAX_CONSULTAS}. Escriba 'salir' para terminar.")
    consultas = 0

    while consultas < MAX_CONSULTAS:
        try:
            entrada = input(
                f"\nConsulta {consultas + 1}/{MAX_CONSULTAS} "
                "(dirección o nombre): "
            )
        except EOFError:
            print("\nFin de la entrada. Programa finalizado.")
            return

        if normalizar(entrada) in ("salir", "q", "exit"):
            print("Salida voluntaria. Programa finalizado.")
            return

        if not entrada.strip():
            print("[!] Entrada vacía (no cuenta como consulta).")
            continue

        consultas += 1
        print("\n".join(consultar(entrada)))

    print(f"\nLímite de {MAX_CONSULTAS} consultas alcanzado.")


if __name__ == "__main__":
    main()
