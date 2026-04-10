def es_fila_valida(fila):
    if not fila or len(fila) != 5:
        return False
    
    sku, nombre, precio, moneda, categoria = fila

    #validar precio
    try:
        float(precio)
    except ValueError:
        return False
    
    #validar moneda

    if moneda not in ["USD", "MXN"]:
        return False
    
    return True