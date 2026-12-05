# Constantes del sistema (UPPER_CASE)
VOLTAJE_INICIAL: float = 24.0
VOLTAJE_MAX_PELIGRO: float = 30.0
VOLTAJE_MIN_DESCONEXION: float = 21.0
VOLTAJE_MAX_FLOTACION: float = 27.5
MAX_CICLOS: int = 20


def monitorear_banco_baterias(
    voltaje_inicial: float = VOLTAJE_INICIAL,
    max_ciclos: int = MAX_CICLOS,
) -> None:
    """Monitorea el estado del banco de baterías INA219."""
    voltios: float = voltaje_inicial
    chequeo_activo: bool = True
    ciclo: int = 0

    while chequeo_activo and ciclo < max_ciclos:
        ciclo += 1
        print(f"Ciclo {ciclo:02d} | {voltios:.1f} V -> ", end="")
        if voltios > VOLTAJE_MAX_PELIGRO:
            print("PELIGRO: Sobretensión extrema. Fusible abierto.")
            chequeo_activo = False
        elif voltios < VOLTAJE_MIN_DESCONEXION:
            print("Protección: Desconexión de carga por descarga")
            voltios += 1.0
        elif VOLTAJE_MIN_DESCONEXION <= voltios <= VOLTAJE_MAX_FLOTACION:
            print("Protección: Sistema operativo en flotación")
            voltios += 0.2
        else:
            print("Protección: Disipador térmico activado")
            voltios -= 1.5
