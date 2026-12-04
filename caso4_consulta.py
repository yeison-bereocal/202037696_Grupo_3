# ESCENARIO 4: Script de Consulta Segura con Diccionarios Anidados
# Sensor: Analizador de Redes Eléctricas Trifásicas (Eastron SDM630)

power_sdm = {
    "0x00": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 250
    },
    "0x06": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 100
    },
    "0x46": {
        "phase": "System",
        "data_format": "Float32",
        "alarm_threshold": 52
    }
}

print("=== SISTEMA DE CONSULTA DE REGISTROS SDM630 ===")
print("Registros disponibles en memoria: 0x00, 0x06, 0x46\n")

# Simulamos consultas seguras usando el método .get()
# 1. Consulta exitosa válida
registro_consultado = "0x00"
resultado = power_sdm.get(registro_consultado)
print(f"Consultando dirección {registro_consultado}:")
if resultado:
    print(f" -> Fase: {resultado.get('phase')}")
    print(f" -> Formato: {resultado.get('data_format')}")
    print(f" -> Alarma: {resultado.get('alarm_threshold')}V")
else:
    print("Error: Registro no encontrado en el mapa de memoria.")

print("-" * 50)

# 2. Consulta errónea controlada (dirección que no existe)
registro_invalido = "0x99"
resultado_error = power_sdm.get(registro_invalido)
print(f"Consultando dirección inválida {registro_invalido}:")
if resultado_error:
    print(resultado_error)
else:
    print(f"Advertencia: La dirección {registro_invalido} no está mapeada en el hardware.")