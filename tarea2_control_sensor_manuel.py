from typing import Dict, Union

# Mapa de memoria global bajo norma PEP 8
MAPA_MODBUS_TUF: Dict[str, Dict[str, Union[str, float]]] = {
    "0x01": {"unit": "m3/h", "multiplier": 0.1, "modbus_type": "Holding"},
    "0x03": {"unit": "m/s", "multiplier": 0.01, "modbus_type": "Input"},
    "0x09": {"unit": "m3", "multiplier": 1.0, "modbus_type": "Holding"},
}


def consultar_sensor() -> None:
    """Realiza la consulta interactiva de registros Modbus TUF-2000M."""
    intentos: int = 0
    max_intentos: int = 3
    print("=== SISTEMA DE CONSULTA MODBUS TUF-2000M ===")
    while intentos < max_intentos:
        direccion: str = input("Ingrese direccion: ").strip()
        registro = MAPA_MODBUS_TUF.get(direccion)
        if registro:
            print(f"Registro {direccion} encontrado")
            break
        intentos += 1
