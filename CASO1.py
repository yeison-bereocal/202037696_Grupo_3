# ESCENARIO 1: Control de Temperatura en Autoclave de Alimentos (Sensor MAX31855)

sistema_activo = True
temperatura = 100  # Valor inicial de prueba en grados Celsius

while sistema_activo:
    if temperatura > 130:
        print(f"Temperatura actual: {temperatura}°C -> ALERTA CRÍTICA: Parada de emergencia")
        sistema_activo = False
    elif temperatura < 115:
        print(f"Temperatura actual: {temperatura}°C -> Estado: Calentando autoclave")
        temperatura += 5
    elif temperatura >= 115 and temperatura <= 121:
        print(f"Temperatura actual: {temperatura}°C -> Estado: Fase estable de esterilización")
        temperatura += 2
    else:
        print(f"Temperatura actual: {temperatura}°C -> Estado: Enfriamiento activo (Simulación de alza)")
        temperatura += 4