class Producto:
    def __init__(self, sku, nombre, precio_mxn, categoria):
        self.sku = sku
        self.nombre = nombre
        self.precio_mxn = precio_mxn
        self.categoria = categoria

    def clasificar(self):
        valor = self.precio_mxn

        if valor < 1122.24:
            return "Economico"
        elif 1122.24 <= valor < 4734.14:
            return "Accesible"
        elif 4734.14 <= valor <= 14731.39:
            return "Medio"
        elif 14731.39 <= valor < 30092.06:
            return "Premium"
        else: 
            return "Lujo"
        
    def __str__(self):
        return f"{self.sku} - {self.nombre} ({self.categoria}) - {self.precio_mxn} MXN"
    
    def __repr__(self):
        return f"Producto(sku='{self.sku}', precio={self.precio_mxn})"