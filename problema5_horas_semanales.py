def analizar_jornada_recurso(registro_recurso):
    """
    Calcula el total de horas semanales (lunes a viernes) de un recurso
    y clasifica su jornada laboral según el umbral de 40 horas.

    Parámetro:
        registro_recurso (list): [nombre, lun, mar, mie, jue, vie]

    Retorna:
        tuple: (nombre, total_horas, clasificacion)
    """
    nombre = registro_recurso[0]
    horas_diarias = registro_recurso[1:]

    # Validación básica de valores no negativos
    for hora in horas_diarias:
        if hora < 0:
            raise ValueError(f"Las horas no pueden ser negativas para {nombre}: {hora}")

    # Estructura repetitiva para acumular las horas de la semana
    total_horas = 0
    for hora in horas_diarias:
        total_horas += hora

    # Estructura de control condicional para clasificar la jornada
    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return nombre, total_horas, clasificacion


def generar_reporte_semanal(matriz_recursos):
    """
    Recorre la matriz de recursos, evalúa cada jornada y muestra el reporte final.
    """
    print("=" * 65)
    print("REPORTE SEMANAL DE HORAS TRABAJADAS Y CLASIFICACIÓN DE JORNADA")
    print("=" * 65)
    print(f"{'Recurso':<20} {'Total Horas':<15} {'Clasificación'}")
    print("-" * 65)

    for recurso in matriz_recursos:
        nombre, total_horas, clasificacion = analizar_jornada_recurso(recurso)
        print(f"{nombre:<20} {total_horas:<15} {clasificacion}")

    print("=" * 65)


def main():
    # Matriz con 4 recursos: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
    matriz_horas = [
        ["Ana Gómez", 8, 8, 8, 8, 8],       # 40 horas -> Horario estándar
        ["Carlos Ruiz", 9, 8.5, 9, 8, 8],  # 42.5 horas -> Sobretiempo
        ["Laura Pérez", 7, 7.5, 8, 7, 6],  # 35.5 horas -> Horario estándar
        ["Diego Mora", 10, 9, 8, 8, 7]     # 42 horas -> Sobretiempo
    ]

    generar_reporte_semanal(matriz_horas)


if __name__ == "__main__":
    main()
