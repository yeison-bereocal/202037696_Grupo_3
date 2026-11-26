"""Sistema integrado de monitoreo y control industrial.

Consolida los modulos de control de presion de gas (Tarea 2), consulta de
registros I2C BME680 (Tarea 3) y validacion iterativa de frecuencia en
inversores solares (Tarea 4) bajo el estandar PEP 8.
"""

from typing import Any, Dict, List

LIMITE_PRESION_CRITICA = 6.0
PRESION_MINIMA_OPERACION = 2.0
PRESION_MAXIMA_OPERACION = 4.5
FRECUENCIA_MINIMA_HZ = 59.5
FRECUENCIA_MAXIMA_HZ = 60.5
MAX_CONSULTAS_SESION = 5

MAPA_REGISTROS_BME680: Dict[str, Dict[str, Any]] = {
    "0x60": {
        "registro": "Configuracion de Filtro",
        "estado": True,
        "valor_calibracion": 12,
        "limite": 100,
    },
    "0x61": {
        "registro": "Control de Gas",
        "estado": True,
        "valor_calibracion": 55,
        "limite": 200,
    },
    "0x62": {
        "registro": "Datos de Humedad",
        "estado": False,
        "valor_calibracion": 88,
        "limite": 90,
    },
}


def simular_control_presion_gas(
    presion_inicial: float = 1.5, ciclos: int = 10
) -> List[float]:
    """Ejecuta el lazo de control de presion para red de gas natural."""
    presion_actual = presion_inicial
    historial_presion: List[float] = []

    for lectura in range(1, ciclos + 1):
        historial_presion.append(round(presion_actual, 2))
        print(f"Lectura {lectura:02d} | Presion: {presion_actual:.2f} Bar")

        if presion_actual >= LIMITE_PRESION_CRITICA:
            print("CRITICO: Ruptura inminente. Valvula bloqueada.")
            break

        if presion_actual < PRESION_MINIMA_OPERACION:
            print("Accion: Inyectando presion a la red.")
            presion_actual += 0.5
        elif (
            PRESION_MINIMA_OPERACION
            <= presion_actual
            <= PRESION_MAXIMA_OPERACION
        ):
            print("Accion: Flujo nominal estabilizado.")
            presion_actual += 0.1
        else:
            print("Accion: Purga de emergencia abierta.")
            presion_actual -= 0.8

    return historial_presion


def consultar_registro_bme680(direccion_hex: str) -> Dict[str, Any]:
    """Consulta de forma segura una direccion de memoria en el sensor."""
    clave_normalizada = direccion_hex.strip().lower()
    registro = MAPA_REGISTROS_BME680.get(clave_normalizada)

    if registro is None:
        print(f"ERROR: La direccion '{clave_normalizada}' no existe.")
        return {}

    print(f"Registro encontrado en {clave_normalizada.upper()}:")
    for parametro, valor in registro.items():
        print(f"  - {parametro}: {valor}")
    return registro


def validar_frecuencia_inversor(frecuencias_nodo: List[float]) -> int:
    """Valida de forma iterativa la estabilidad de frecuencia (59.5-60.5 Hz).

    Reemplaza la recursion profunda por un bucle lineal O(n) seguro y de
    bajo consumo de CPU.
    """
    desfases_detectados = 0
    for frecuencia_actual in frecuencias_nodo:
        if (
            frecuencia_actual < FRECUENCIA_MINIMA_HZ
            or frecuencia_actual > FRECUENCIA_MAXIMA_HZ
        ):
            desfases_detectados += 1
    return desfases_detectados


def ejecutar_sistema_integrado() -> None:
    """Punto de entrada principal para validar todos los subsistemas."""
    print("=== 1. SUBSISTEMA DE PRESION DE GAS (XMLP010BC71F) ===")
    simular_control_presion_gas()

    print("\n=== 2. SUBSISTEMA DE REGISTROS I2C (BME680) ===")
    consultar_registro_bme680("0x60")
    consultar_registro_bme680("0x61")

    print("\n=== 3. SUBSISTEMA DE FRECUENCIA INVERSOR SOLAR ===")
    lecturas_red = [60.1, 59.9, 60.0, 59.6, 60.4] * 800
    total_desfases = validar_frecuencia_inversor(lecturas_red)
    print(
        f"Lecturas procesadas: {len(lecturas_red)} | "
        f"Desfases detectados: {total_desfases}"
    )


if __name__ == "__main__":
    ejecutar_sistema_integrado()
