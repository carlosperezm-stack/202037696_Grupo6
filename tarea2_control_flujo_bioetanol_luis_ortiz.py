"""Control de flujo para una destiladora de bioetanol.

Escenario 4 de la Tarea 2 del curso Lenguajes Interpretados.
Los valores y reglas corresponden al trabajo individual presentado.
"""

CAUDAL_INICIAL_L_MIN = 10.0
MAX_ITERACIONES = 50
CAUDAL_MIN_OPTIMO_L_MIN = 12.0
CAUDAL_MAX_OPTIMO_L_MIN = 18.0
CAUDAL_CRITICO_L_MIN = 25.0
INCREMENTO_ENTRADA_L_MIN = 1.5
AJUSTE_ZONA_OPTIMA_L_MIN = 0.1
REDUCCION_SALIDA_L_MIN = 2.0


def controlar_caudal(caudal_inicial=CAUDAL_INICIAL_L_MIN):
    """Simula el control del caudal y devuelve el historial de eventos."""
    caudal = float(caudal_inicial)
    historial = []

    for ciclo in range(1, MAX_ITERACIONES + 1):
        evento = {
            "ciclo": ciclo,
            "caudal_inicial_l_min": caudal,
            "accion": "",
            "caudal_final_l_min": caudal,
        }

        if caudal > CAUDAL_CRITICO_L_MIN:
            evento["accion"] = "Lote descartado por turbulencia"
            historial.append(evento)
            break
        elif caudal < CAUDAL_MIN_OPTIMO_L_MIN:
            evento["accion"] = "Apertura de electroválvula"
            caudal += INCREMENTO_ENTRADA_L_MIN
        elif caudal <= CAUDAL_MAX_OPTIMO_L_MIN:
            evento["accion"] = "Caudal en zona óptima"
            caudal += AJUSTE_ZONA_OPTIMA_L_MIN
        else:
            evento["accion"] = "Cierre de compuerta por exceso de flujo"
            caudal -= REDUCCION_SALIDA_L_MIN

        evento["caudal_final_l_min"] = caudal
        historial.append(evento)

    return historial


def main():
    """Ejecuta una simulación e imprime el historial del control."""
    for evento in controlar_caudal():
        print(f"\nCiclo de control: {evento['ciclo']}")
        print(
            "Caudal actual: "
            f"{evento['caudal_inicial_l_min']:.2f} L/min"
        )
        print(f"Ajuste: {evento['accion']}")
        print(
            "Caudal resultante: "
            f"{evento['caudal_final_l_min']:.2f} L/min"
        )


if __name__ == "__main__":
    main()
