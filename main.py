from models.producto import Producto
from utils.io_helpers import leer_csv, escribir_csv
from utils.validators import es_fila_valida

def convertir_a_mxn(precio, moneda):
    precio = float(precio)
    if moneda == "USD":
        precio = precio * 17.50
    return round(precio, 2)

def main():
    ruta = "datos/inventario_productos.csv"
    filas = leer_csv(ruta)

    productos = []

    for fila in filas:
        if not es_fila_valida(fila):
            continue

        sku, nombre, precio, moneda, categoria = fila

        precio_mxn = convertir_a_mxn(precio, moneda)

        producto = Producto(sku, nombre, precio_mxn, categoria)
        productos.append(producto)

    productos.sort(key=lambda x: x.sku)

    detalle = []
    for p in productos:
        detalle.append([
            p.sku,
            p.nombre,
            p.categoria,
            f"{p.precio_mxn: .2f}",
            p.clasificar()
        ])
    
    escribir_csv(
        "salidas/reporte_detalle.csv",
        ["sku", "nombre", "categoria", "precio_mxn", "rango_precio"],
        detalle
    )

    resumen = {}

    for p in productos:
        cat = p.categoria

        if cat not in resumen:
            resumen[cat] = {
                "conteo": 0,
                "suma": 0.0,
                "maximo": float("-inf")
            }

        resumen[cat]["conteo"] += 1
        resumen[cat]["suma"] += p.precio_mxn
        resumen[cat]["maximo"] = max(resumen[cat]["maximo"], p.precio_mxn)

    resultado = []

    for cat, datos in resumen.items():
        promedio = datos["suma"] / datos["conteo"]

        resultado.append([
            cat,
            str(datos["conteo"]),
            f"{promedio:.2f}",
            f"{datos['maximo']:.2f}"
        ])

    resultado.sort(key=lambda x: (-int(x[1]), x[0]))

    escribir_csv(
        "salidas/reporte_resumen.csv",
        ["categoria", "conteo", "promedio", "maximo"],
        resultado
    )

if __name__ == "__main__":
    main()