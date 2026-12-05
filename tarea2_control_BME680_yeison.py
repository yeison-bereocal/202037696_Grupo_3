from typing import Any, Dict

MAX_INTENTOS: int = 5

MAPA_BME680: Dict[str, Dict[str, Any]] = {
    "0x60": {
        "registro": "Configuración de Filtro",
        "status": True,
        "calib_val": 12,
        "limit": 100,
    },
    "0x61": {
        "registro": "Control de Gas",
        "status": True,
        "calib_val": 55,
        "limit": 200,
    },
    "0x62": {
        "registro": "Datos de Humedad",
        "status": False,
        "calib_val": 88,
        "limit": 90,
    },
}


def consultar_registros_bme680() -> None:
    """Ejecuta el sistema interactivo de consulta I2C del BME680."""
    print("=" * 60)
    print(" SISTEMA DE CONSULTA DE REGISTROS DE MEMORIA - BME680 ")
    print("=" * 60)

    for consulta in range(1, MAX_INTENTOS + 1):
        print(f"\n[Consulta {consulta} de {MAX_INTENTOS}]")
        direccion = input(
            "Ingrese la dirección hexadecimal (ej. 0x60) o 'salir': "
        ).strip().lower()

        if direccion == "salir":
            print("\n[INFO] Consulta finalizada por el usuario.")
            return

        datos_registro = MAPA_BME680.get(direccion)

        if datos_registro is not None:
            print(
                f"\nREGISTRO ENCONTRADO EN LA DIRECCIÓN "
                f"{direccion.upper()}:"
            )
            print("-" * 45)
            for parametro, valor in datos_registro.items():
                print(f" - {parametro.upper():<12}: {valor}")
            print("-" * 45)
        else:
            print(
                f"\nERROR DE LECTURA: La dirección '{direccion}' "
                "no existe en la memoria."
            )

    print(
        "\n[ALERTA] Se ha alcanzado el límite máximo de consultas "
        "de la sesión."
    )


if __name__ == "__main__":
    consultar_registros_bme680()

