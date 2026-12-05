# Nombre del estudiante: Amir Alejandro Hernandez Pajaro
# Grupo: 213022_116
# Programa: Ingenieria Electronica
# Código Fuente: AMHZP

# Datos iniciales: matriz de sesiones
# Formato por fila: [ID del Cliente, Duración (segundos), Número de clics]
sesiones = [
    ["CLI-101", 240, 12],  # Alto: duracion > 180 y clics > 8
    ["CLI-102", 45, 6],     # Bajo: duracion < 60
    ["CLI-103", 120, 2],    # Bajo: clics < 3
    ["CLI-104", 150, 6],    # Medio: valores intermedios
    ["CLI-105", 180, 9],    # Medio: duracion no supera 180 estrictamente
    ["CLI-106", 60, 3]      # Medio: en el límite mínimo no bajo
]


def clasificar_compromiso(duracion, clics):
    """
    Calcula el nivel de compromiso ('Alto', 'Bajo' o 'Medio')
    a partir de la duración de la sesión en segundos y el número de clics.
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe(matriz_sesiones):
    """
    Recorre la matriz de sesiones e imprime el informe con el ID
    del cliente y su clasificación final de compromiso.
    """
    print("INFORME DE COMPROMISO POR SESIÓN")
    print(f"{'ID Cliente':<12} | {'Clasificación'}")
    print("-" * 28)

    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        nivel = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<12} | {nivel}")


if __name__ == "__main__":
    generar_informe(sesiones)