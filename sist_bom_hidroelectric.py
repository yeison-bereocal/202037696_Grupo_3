#Código corregido - Paso 4
monitoreo = True
nivel = 10
muestras = 0
limite_muestras = 20
while monitoreo and muestras < limite_muestras:
    if nivel == 0 or nivel == 100:
        print ("ERROR: Falla de lectura del sensor")
        monitoreo = False
    elif nivel < 15:
        print ("Control: Bomba encendida - Nivel bajo")
        nivel += 5
    elif nivel >= 15 and nivel <= 85:
        print ("Control: Operación hidráulica normal")
        nivel += 2
    else:
        print ("Control: Bomba apagada - Tanque lleno")
        nivel -= 4
        muestras += 1
print ("Fin del monitoreo.")
print ("Nivel final:", nivel)
print ("Muestras realizadas:", muestras) 
