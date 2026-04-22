import math
from datetime import datetime


# constantes de materiales tecnicas 
LADRILLOS_X_M2 = 15 # ladrillos por metro cuadrado
CEMENTO_X_M2 = 2.5  # sacos de cemento por metro cuadrado kg 
ARENA_X_M2 = 0.02   # m3 de arena por m2 de pared
LITROS_PINTURA_X_M2 = 0.12 # litros de pintura por m2


def guardar_archivos(res):
    fecha_hora = datetime.now().strftime("%d/%m/%Y %H:%M")

    with open("presupuesto.txt", "a", encoding="utf-8") as f:
        f.write(f"\n ---- CALCULO DEL {fecha_hora} ---- \n")
        f.write(f"Superficie: {res['area']} m2\n")
        f.write(f"• Ladrillos: {res['ladrillos']} un.\n")
        f.write(f"• Cemento: {res['cemento']} kg\n")
        f.write(f"• Arena: {res['arena']} m³\n")
        f.write(f"• Pintura: {res['pintura']} lts.\n")
        f.write("-" * 30 + "\n")

def calcular_materiales(largo, alto):
    area = largo * alto

    return {
        "area": area,
        "ladrillos": math.ceil(area * LADRILLOS_X_M2),
        "cemento": round(area * CEMENTO_X_M2, 2),
        "arena": round(area * ARENA_X_M2, 3),
        "pintura": round(area * LITROS_PINTURA_X_M2, 2)
    }

def menu():
    print("\n" + "="*30)
    print(" CALCULADORA PARA ARQUITECTURA ")
    print("="*30)

    try:
        largo = float(input("Largo de la pared (m): "))
        alto = float(input("Alto de la pared (m): "))
        
        resultados = calcular_materiales(largo, alto)

        # mostrar en pantalla
        print(f"\n--- RESULTADOS ---")
        print(f"• Superficie: {resultados['area']} m²")
        print(f"• Ladrillos: {resultados['ladrillos']}")
        print(f"• Cemento: {resultados['cemento']} kg")
        print(f"• Arena: {resultados['arena']} m³")
        print(f"• Pintura: {resultados['pintura']} lts.")
        print("-" * 30)
        
        # GUARDAR EN ARCHIVO
        guardar_archivos(resultados)
        print("\n[✔] Cálculo guardado en 'presupuesto.txt'")
        
    except ValueError:
        print("\n[!] Error: Ingresá solo números.")

if __name__ == "__main__":
    while True:
        menu()
        if input("\n¿Otro cálculo? (s/n): ").lower() != 's':
            break