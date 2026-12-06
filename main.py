"""Módulo principal de integración del sistema industrial - Grupo 3.

Ejecuta de forma continua los subsistemas de control (Tarea 2) y verifica
los mapas de memoria/diccionarios (Tarea 3) de los cinco integrantes.
"""

from typing import Any, Dict

from tarea2_autoclave_jesus import controlar_temperatura_autoclave
from tarea2_baterias_dayana import monitorear_banco_baterias
from tarea2_control_bioetanol_mauricio import simular_control_flujo
from tarea2_control_bme680_yeison import simular_dosificacion_gas
from tarea2_modbus_manuel import MAPA_MODBUS_TUF
from tarea3_diccionario_mppt_mauricio import MPPT_PHOCOS
from tarea3_diccionario_mppt_yeison import MAPA_BME680
from tarea3_mpu6050_dayana import REGISTROS_MPU
from tarea3_red_jesus import POWER_SDM
from tarea3_tanque_manuel import monitorear_nivel_tanque


def verificar_diccionario(
    nombre_modulo: str,
    diccionario: Dict[str, Dict[str, Any]],
    direccion_prueba: str,
) -> None:
    """Consulta de forma segura un registro en los diccionarios de Tarea 3."""
    print(f"\n--- Consulta automática: {nombre_modulo} ---")
    registro = diccionario.get(direccion_prueba)
    if registro is not None:
        print(f"Dirección {direccion_prueba} operativa: {registro}")
    else:
        print(f"Dirección {direccion_prueba} no encontrada en el mapa.")


def ejecutar_sistema_integrado() -> None:
    """Ejecuta en secuencia continua los 5 módulos de control y registros."""
    print("=" * 65)
    print(" INICIO DEL SISTEMA INTEGRADO DE AUTOMATIZACIÓN - GRUPO 3 ")
    print("=" * 65)

    print("\n[FASE 1] Ejecución de lazos de control industrial:")
    simular_control_flujo()
    simular_dosificacion_gas()
    monitorear_banco_baterias()
    monitorear_nivel_tanque()
    controlar_temperatura_autoclave()

    print("\n[FASE 2] Verificación de registros y mapas de memoria:")
    verificar_diccionario("Controlador Solar MPPT (Mauricio)", MPPT_PHOCOS, "0x10")
    verificar_diccionario("Sensor Ambiental BME680 (Yeison)", MAPA_BME680, "0x60")
    verificar_diccionario("Acelerómetro MPU-6050 (Dayana)", REGISTROS_MPU, "0x3B")
    verificar_diccionario("Caudalímetro Modbus (Manuel)", MAPA_MODBUS_TUF, "0x01")
    verificar_diccionario("Analizador de Red SDM (Jesús)", POWER_SDM, "0x00")

    print("\n" + "=" * 65)
    print(" EJECUCIÓN INTEGRADA FINALIZADA SIN ERRORES ")
    print("=" * 65)


if __name__ == "__main__":
    ejecutar_sistema_integrado()
