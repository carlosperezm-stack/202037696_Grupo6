## ESCENARIO 1: Control de Temperatura en Autoclave de Alimentos (Sensor MAX31855)

# variables
temperatura = 110  # Lectura inicial
sistema_activo = True
lectura = 0
max_lecturas = 15  # Límite de control para evitar bucles infinitos

while sistema_activo and lectura < max_lecturas:
    lectura += 1

    if temperatura > 130:
        print(f"Lectura {lectura} [{temperatura}°C]: ALERTA CRÍTICA - Parada de emergencia")
        sistema_activo = False
    elif temperatura < 115:
        print(f"Lectura {lectura} [{temperatura}°C]: Estado - Calentando autoclave")
        temperatura += 2
    elif temperatura >= 115 and temperatura <= 121:
        print(f"Lectura {lectura} [{temperatura}°C]: Estado - Fase estable de esterilización")
        temperatura += 1
    else:
        print(f"Lectura {lectura} [{temperatura}°C]: Estado - Enfriamiento activo")
        temperatura -= 3

print("--- SIMULACIÓN FINALIZADA CON ÉXITO ---")
