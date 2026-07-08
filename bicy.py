import random

# --- Variables principales ---
puntos = 0
obstaculos = ["pumptrack", "mesetas", "peraltes", "partidor"]
historial = []

# Diccionario que asocia cada obstáculo con la acción correcta
acciones_correctas = {
    "pumptrack": "bombeas",
    "mesetas": "saltas",
    "peraltes": "bombeas",
    "partidor": "pedaleas"
}

# --- Función para avanzar ---
def avanzar():
    global puntos
    obstaculo = random.choice(obstaculos)
    print(f" Avanzas y aparece un {obstaculo}!")
    accion_jugador = input("¿pedaleas, saltas o bombeas? ").lower()

    # Comparar acción del jugador con la acción correcta
    if accion_jugador == acciones_correctas[obstaculo]:
        puntos += 10
        print("¡Bien hecho! +10 puntos")
    else:
        puntos -= 5
        print("Te caíste -5 puntos")

    historial.append((obstaculo, accion_jugador, puntos))

# --- Función para guardar resultados ---
def guardar_resultado(nombre):
    with open("resultados_bici.txt", "a") as archivo:
        archivo.write(f"{nombre}: {puntos} puntos\n")

# --- Función principal ---
def jugar():
    nombre = input("Tu nombre: ")
    print("Comienza tu recorrido ")
    for _ in range(5):
        avanzar()
    print(f"Fin del recorrido, {nombre}! Total: {puntos} puntos")
    guardar_resultado(nombre)

# --- Ejecutar ---
if __name__ == "__main__":
    jugar()




