def leer_csv(ruta):
    filas = []
    with open(ruta, "r", encoding="utf-8") as f:
        lineas = f.readlines()

        for linea in lineas[1:]:
            linea = linea.strip()
            if linea:
                filas.append(linea.split(","))

    return filas

def escribir_csv(ruta, header, filas):
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(",".join(header) + "\n")
        for fila in filas:
            f.write(",".join(fila) + "\n")