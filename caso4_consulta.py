from typing import Dict, Union

# ESCENARIO 4: Analizador de redes eléctricas trifásicas
POWER_SDM: Dict[str, Dict[str, Union[str, int]]] = {
    "0x00": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 250,
    },
    "0x06": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 100,
    },
    "0x46": {
        "phase": "System",
        "data_format": "Float32",
        "alarm_threshold": 52,
    },
}
