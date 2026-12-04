# Lenguajes Interpretados - Tarea 3
# Escenario 5: Controlador de Carga Solar Fotovoltaica (Phocos MPPT)
# Autor: Mauricio José Gómez Rubio

MPPT_PHOCOS = {
    "0x10": {
        "hardware_source": "PV_ARRAY",
        "max_safe_value": 150.0,
        "system_flag": True,
    },
    "0x11": {
        "hardware_source": "BATTERY",
        "max_safe_value": 60.0,
        "system_flag": True,
    },
    "0x15": {
        "hardware_source": "LOAD_RELAY",
        "max_safe_value": 20.0,
        "system_flag": False,
    },
}


def consultar_registro_mppt():
    """Consulta de forma segura los registros del controlador Phocos."""
    max_intentos = 3
    intentos = 0

    print("--- SISTEMA INTERACTIVO DE CONSULTA DE REGISTROS MPPT ---")

    while intentos < max_intentos:
        direccion = input(
            "\nIngrese dirección hexadecimal a consultar (ej. 0x10): "
        ).strip()

        registro = MPPT_PHOCOS.get(direccion)

        if registro:
            print(f"¡Registro {direccion} encontrado con éxito!")
            print(f" -> Origen de Hardware: {registro['hardware_source']}")
            print(f" -> Límite Máximo Seguro: {registro['max_safe_value']}")
            print(f" -> Bandera del Sistema: {registro['system_flag']}")
            break

        intentos += 1
        print(
            f"Dirección inválida o inexistente. "
            f"Intentos: {intentos}/{max_intentos}"
        )


if __name__ == "__main__":
    consultar_registro_mppt()
