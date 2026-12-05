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
                print(f" - 
        "limit": 200
    },
    "0x62": {
        "registro": "Datos de Humedad",
        "status": False,
        "calib_val": 88,
        "limit": 90
    }
}

# Control numérico para evitar desbordamiento de memoria
MAX_INTENTOS = 5
contador_consultas = 0

print("=" * 60)
print("  SISTEMA DE CONSULTA DE REGISTROS DE MEMORIA - BME680  ")
print("=" * 60)

while contador_consultas < MAX_INTENTOS:
    contador_consultas += 1
    print(f"\n[Consulta {contador_consultas} de {MAX_INTENTOS}]")
    
    # Lectura de la dirección física
    direccion = input("Ingrese la dirección hexadecimal (ej. 0x60) o 'salir': ").strip().lower()
    
    if direccion == "salir":
        print("\n[INFO] Consulta finalizada por el usuario.")
        break
    
    # Acceso seguro utilizando el método .get()
    datos_registro = mapa_bme680.get(direccion)
    
    if datos_registro is not None:
        print(f"\n✅ REGISTRO ENCONTRADO EN LA DIRECCIÓN {direccion.upper()}:")
        print("-" * 45)
        for parametro, valor in datos_registro.items():
            print(f"   • {parametro.upper():<12}: {valor}")
        print("-" * 45)
    else:
        print(f"\n❌ ERROR DE LECTURA: La dirección '{direccion}' no existe en la memoria.")

if contador_consultas == MAX_INTENTOS:
    print("\n[ALERTA] Se ha alcanzado el límite máximo de consultas de la sesión.")
