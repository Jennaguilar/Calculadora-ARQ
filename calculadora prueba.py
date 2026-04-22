print("--- Calculadora de Materiales ---") ##imprimimos el titulo 

## Pedimos datos (devuelve string por defecto, casteamos con float)
largo = float(input("Ingrese el largo de la pared (metros): "))
alto = float(input("Ingrese el alto de la pared (metros): "))


# Calculo de area
area = largo * alto

# Definimos una constante aprox. ej: ladrillos del 18 x m2
# mayusculas por convencion

LADRILLOS_POR_M2 = 15

total_ladrillos = area * LADRILLOS_POR_M2

# Formateo de strings 
print(f"\nResultados: ")
print(f"Area total: {area} m2")
print(f"Necesitaras aproximadamente: {total_ladrillos:.0f} ladrillos.")