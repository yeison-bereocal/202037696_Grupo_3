# ESCENARIO 2: Dosificación de Presión en Red de Gas Natural
# Transductor: XMLP010BC71F

PRESION_CRITICA_BAR: float = 6.0
PRESION_MINIMA_BAR: float = 2.0
PRESION_MAXIMA_NOMINAL_BAR: float = 4.5


def simular_dosificacion_gas(
    presion_inicial: float = 1.5, total_lecturas: int = 10
) -> None:
    """Simula el control de presión en una red de gas natural."""
    presion = presion_inicial

    for lectura in range(1, total_lecturas + 1):
        print(
            f"--- Lectura {lectura:02d} | "
            f"Presión actual: {presion:.2f} Bar ---"
        )

        # 1. Evaluación de condición crítica de seguridad
        if presion >= PRESION_CRITICA_BAR:
            print("CRÍTICO: Ruptura inminente. Abortar.")
            break

        # 2. Control de rangos operacionales
        if presion < PRESION_MINIMA_BAR:
            print("Acción: Inyectando presión a la red")
            presion += 0.5
        elif PRESION_MINIMA_BAR <= presion <= PRESION_MAXIMA_NOMINAL_BAR:
            print("Acción: Flujo nominal estabilizado")
            presion += 0.1
        else:
            print("Acción: Purga de emergencia abierta")
            presion -= 0.8


if __name__ == "__main__":
    simular_dosificacion_gas()


