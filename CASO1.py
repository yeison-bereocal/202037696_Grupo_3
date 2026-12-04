# ESCENARIO 1: Control térmico en autoclave de alimentos
TEMP_INICIAL: int = 100
TEMP_CRITICA: int = 130
TEMP_MIN_ESTERILIZACION: int = 115
TEMP_MAX_ESTERILIZACION: int = 121


def controlar_temperatura_autoclave(
    temperatura_inicial: int = TEMP_INICIAL,
) -> None:
    """Simula el control térmico en una autoclave de alimentos."""
    sistema_activo: bool = True
    temperatura: int = temperatura_inicial

    while sistema_activo:
        if temperatura > TEMP_CRITICA:
            print(
                f"Temperatura: {temperatura}°C -> "
                "ALERTA CRÍTICA: Parada de emergencia"
            )
            sistema_activo = False
        elif temperatura < TEMP_MIN_ESTERILIZACION:
            print(
                f"Temperatura: {temperatura}°C -> "
                "Estado: Calentando autoclave"
            )
            temperatura += 5
        elif (
            TEMP_MIN_ESTERILIZACION
            <= temperatura
            <= TEMP_MAX_ESTERILIZACION
        ):
            print(
                f"Temperatura: {temperatura}°C -> "
                "Estado: Fase estable de esterilización"
            )
            temperatura += 2
        else:
            print(
                f"Temperatura: {temperatura}°C -> "
                "Estado: Enfriamiento activo (Simulación de alza)"
            )
            temperatura += 4
