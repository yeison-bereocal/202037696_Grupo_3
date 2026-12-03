# Script de consulta dinamica para registros Modbus TUF-2000M
# Curso: Lenguajes Interpretados - UNAD

# Estructura limpia de diccionario anidado
modbus_tuf = {
    "0x01": {
        "unit": "m3/h",
        "multiplier": 0.1,
        "modbus_type": "Holding"
    },
    "0x03": {
        "unit": "m/s",
        "multiplier": 0.01,
        "modbus_type": "Input"
    },
    "0x09": {
        "unit": "m3",
        "multiplier": 1.0,
        "modbus_type": "Holding"
    }
}

def consultar_sensor():
    intentos = 0
    max_intentos = 3  # Control de ciclo para evitar desbordamiento de memoria

    print("=== SISTEMA DE CONSULTA MODBUS TUF-2000M ===")
    
    while intentos < max_intentos:
        # Captura y limpieza de espacio en blanco
        direccion = input("\nIngrese la direccion hexadecimal (ej. 0x01, 0x03, 0x09): ").strip()
        
        # Acceso seguro mediante el metodo .get()
        registro = modbus_tuf.get(direccion)

        if registro:
            print(f"\n[OK] Registro {direccion} encontrado en memoria:")
            print(f"  - Unidad de medida: {registro.get('unit')}")
            print(f"  - Factor multiplicador: {registro.get('multiplier')}")
            print(f"  - Tipo de registro Modbus: {registro.get('modbus_type')}")
            break
        else:
            intentos += 1
            print(f"[ERROR] La direccion '{direccion}' no existe en el mapa de memoria.")
            print(f"Intentos restantes: {max_intentos - intentos}")

    if intentos == max_intentos:
        print("\n[ALERT] Limite de intentos alcanzado. Proceso interrumpido por seguridad.")

if __name__ == "__main__":
    consultar_sensor()