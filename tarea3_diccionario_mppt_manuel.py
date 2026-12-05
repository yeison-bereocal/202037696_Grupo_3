# Constantes del sistema bajo norma PEP 8
NIVEL_MINIMO_CRITICO: int = 0
NIVEL_MAXIMO_CRITICO: int = 100
NIVEL_UMBRAL_BAJO: int = 15
NIVEL_UMBRAL_ALTO: int = 85
LIMITE_MUESTRAS: int = 20


def monitorear_nivel_tanque(
    nivel_inicial: int = 10,
    limite: int = LIMITE_MUESTRAS,
) -> None:
    """Monitorea y regula el nivel hidráulico del tanque."""
    monitoreo: bool = True
    nivel: int = nivel_inicial
    muestras: int = 0

    while monitoreo and muestras < limite:
        muestras += 1
        if nivel == NIVEL_MINIMO_CRITICO or nivel == NIVEL_MAXIMO_CRITICO:
            print("ERROR: Falla de lectura del sensor")
            monitoreo = False
        elif nivel < NIVEL_UMBRAL_BAJO:
            print("Control: Bomba encendida - Nivel bajo")
            nivel += 5
        elif NIVEL_UMBRAL_BAJO <= nivel <= NIVEL_UMBRAL_ALTO:
            print("Control: Operación hidráulica normal")
            nivel += 2
        else:
            print("Control: Bomba apagada - Tanque lleno")
            nivel -= 4
    print("Fin del monitoreo.")
