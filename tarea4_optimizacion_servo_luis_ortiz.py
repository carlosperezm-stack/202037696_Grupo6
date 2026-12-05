"""Optimización del procesamiento de ángulos de servomotores.

Escenario 5 de la Fase 4. La versión optimizada reproduce la conversión
a entero por truncamiento hacia cero mediante math.trunc.
"""

import math
from timeit import timeit

ANGULOS_EJE_ROBOT = [45.5, 90.2, 12.3, 179.9] * 4000


def procesar_coordenadas_servo_original():
    """Implementa la conversión original mediante texto y split."""
    angulos_enteros = []

    for angulo in ANGULOS_EJE_ROBOT:
        cadena_texto = str(angulo)
        parte_entera = cadena_texto.split(".")[0]
        valor_final = int(parte_entera)
        angulos_enteros.append(valor_final)

    return angulos_enteros


def procesar_coordenadas_servo_optimizado():
    """Trunca los ángulos a enteros sin conversiones intermedias a texto."""
    return list(map(math.trunc, ANGULOS_EJE_ROBOT))


def validar_equivalencia():
    """Comprueba que ambas implementaciones producen el mismo resultado."""
    resultado_original = procesar_coordenadas_servo_original()
    resultado_optimizado = procesar_coordenadas_servo_optimizado()

    assert resultado_original == resultado_optimizado
    assert len(resultado_original) == len(resultado_optimizado) == 16000

    return True


def medir_rendimiento():
    """Mide ambas funciones; los tiempos dependen del equipo y del entorno."""
    tiempo_original = timeit(
        procesar_coordenadas_servo_original,
        number=1,
    )
    tiempo_optimizado = timeit(
        procesar_coordenadas_servo_optimizado,
        number=1,
    )

    return tiempo_original, tiempo_optimizado


def main():
    """Valida la equivalencia y muestra una medición local de referencia."""
    validar_equivalencia()
    tiempo_original, tiempo_optimizado = medir_rendimiento()

    print("Equivalencia funcional verificada.")
    print(f"Elementos procesados: {len(ANGULOS_EJE_ROBOT)}")
    print(f"Tiempo original: {tiempo_original * 1_000_000:.2f} µs")
    print(f"Tiempo optimizado: {tiempo_optimizado * 1_000_000:.2f} µs")


if __name__ == "__main__":
    main()
