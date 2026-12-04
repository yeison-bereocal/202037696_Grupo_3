# Lenguajes Interpretados - Tarea 2
# Escenario 4: Control de Flujo en Destiladora de Bioetanol
# Autor: Mauricio José Gómez Rubio

def simular_control_flujo():
    """Simula el control de caudal en una destiladora de bioetanol."""
    caudal = 10.0

    # Límite de seguridad: máximo 50 iteraciones de control por lote
    for ciclo in range(50):
        # 1. Validación crítica de seguridad
        if caudal > 25:
            print(
                f"Ciclo {ciclo}: VALIDACIÓN - Lote descartado "
                "por turbulencia."
            )
            break

        # 2. Control de bajo flujo
        if caudal < 12:
            print(
                f"Ciclo {ciclo}: Ajuste - Abriendo electroválvula "
                f"de entrada (Caudal: {caudal:.1f} L/min)"
            )
            caudal += 1.5

        # 3. Control en zona óptima de operación
        elif 12 <= caudal <= 18:
            print(
                f"Ciclo {ciclo}: Ajuste - Caudal de destilación en "
                f"zona óptima (Caudal: {caudal:.1f} L/min)"
            )
            caudal += 0.1

        # 4. Control de exceso de flujo
        else:
            print(
                f"Ciclo {ciclo}: Ajuste - Cerrando compuerta por exceso "
                f"de flujo (Caudal: {caudal:.1f} L/min)"
            )
            caudal -= 2.0


if __name__ == "__main__":
    simular_control_flujo()
