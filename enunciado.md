# Examen Parcial 1 - Programación para Ciencia de Datos

## Sistema de Inventario de Electrónica

**Matrícula:** `2025631038`
**Fecha límite de entrega:** (por definir)
**Valor:** 100 puntos

---

## Contexto

Una cadena de tiendas de electrónica importa productos de EE.UU. y necesita un sistema para convertir precios de dólares a pesos mexicanos, clasificar productos por rango de precio y generar reportes por categoría. Los datos llegan mezclados: algunos precios ya están en MXN y otros en USD.

---

## Datos de Entrada

El archivo `datos/inventario_productos.csv` contiene registros con las siguientes columnas:

| Columna | Tipo esperado | Descripción |
|---------|---------------|-------------|
| `sku` | texto | Código de producto |
| `nombre` | texto | Nombre del producto |
| `precio` | numérico (decimal) | Precio |
| `moneda` | texto (`USD` o `MXN`) | Moneda (USD o MXN) |
| `categoria` | texto | Categoría |

**Unidades posibles:** `USD` (Dólares (USD)) y `MXN` (Pesos (MXN))

**Importante:** El archivo contiene aproximadamente 1000 registros. Algunos registros
contienen errores intencionales (valores no numéricos, unidades inválidas, columnas
faltantes o sobrantes, líneas vacías). Tu programa debe manejar estos casos sin
detenerse.

### Huella de integridad de los datos

El archivo de datos proporcionado tiene el siguiente hash SHA-256:

```
b4f5d7cec6e4a33962a1a7255d587cf99c4bf6762b5c3b53743ec65f783e7bff
```

**No modifiques el archivo de datos.** Este hash se verificará automáticamente al
calificar tu examen. Si el hash no coincide, se considerará que los datos fueron
alterados y se penalizará la calificación.

> Para verificar el hash de tu archivo puedes usar:
> ```python
> import hashlib
> with open("datos/inventario_productos.csv", "r", encoding="utf-8") as f:
>     print(hashlib.sha256(f.read().encode("utf-8")).hexdigest())
> ```

---

## Reglas de Procesamiento

### 1. Lectura del archivo
Lee el archivo CSV desde `datos/inventario_productos.csv`. El archivo usa comas (`,`) como
separador. La primera línea es el encabezado con los nombres de las columnas.

**¿Cómo leerlo?** Abre el archivo con `open()`, lee todas las líneas, separa la
primera línea (header) del resto. Para cada línea de datos, usa `.split(",")` para
obtener los valores individuales.

### 2. Validación de cada fila
Para cada fila del archivo (después del header), verifica que sea válida. Una fila
es **inválida** y debe ignorarse si cumple cualquiera de estas condiciones:

- **Línea vacía:** la línea no contiene texto (o solo espacios en blanco)
- **Número incorrecto de columnas:** al separar por coma, no resultan exactamente
  5 valores
- **Valor no numérico:** el campo `precio` no se puede convertir a `float`
  (usa `try/except ValueError`)
- **Unidad no reconocida:** el campo `moneda` no es ni `USD` ni `MXN`
  (la comparación es sensible a mayúsculas/minúsculas)

**Importante:** Tu programa no debe detenerse ni mostrar errores cuando encuentre
filas inválidas; simplemente las ignora y continúa con la siguiente.

### 3. Conversión de unidades
Para los registros válidos, convierte los valores que están en `USD` a `MXN`
usando la fórmula:

```
MXN = USD × 17.50
```

En Python:
```python
mxn = usd * 17.50
```

Los valores que **ya están en `MXN`** se mantienen sin cambio alguno.

Después de la conversión, redondea el resultado a **2 decimales**
usando la función `round()`.

### 4. Clasificación
Clasifica cada registro según el valor **ya convertido** a `MXN`:

| Categoría | Rango (MXN) | Regla |
|-----------|------|-------|
| Económico | < 1122.24 | `valor < 1122.24` |
| Accesible | 1122.24 - 4734.14 | `1122.24 <= valor < 4734.14` |
| Medio | 4734.14 - 14731.39 | `4734.14 <= valor < 14731.39` |
| Premium | 14731.39 - 30092.06 | `14731.39 <= valor < 30092.06` |
| Lujo | >= 30092.06 | `valor >= 30092.06` |


> **Convención de límites:** Los límites inferiores son **inclusivos** (`>=`) y los
> superiores son **exclusivos** (`<`), excepto en la última categoría donde solo hay
> límite inferior inclusivo.

### 5. Generación de archivos de salida

Tu programa debe generar **dos archivos CSV** en la carpeta `salidas/`. A continuación
se describe cada uno en detalle.

---

## Archivo de Salida 1: `salidas/reporte_detalle.csv`

Este archivo contiene **un registro por cada fila válida** del archivo de entrada,
con el valor ya convertido y su clasificación.

### Columnas del archivo

| # | Columna | Tipo | Descripción | Ejemplo |
|---|---------|------|-------------|---------|
| 1 | `sku` | texto | ID original, copiado tal cual de la entrada | `PROD-0001` |
| 2 | `nombre` | texto | Nombre original, copiado tal cual de la entrada | (varía) |
| 3 | `categoria` | texto | Grupo/categoría original | (varía) |
| 4 | `precio_mxn` | decimal | Valor convertido a MXN, con 2 decimales | `37.50` |
| 5 | `rango_precio` | texto | Clasificación asignada según los umbrales | (varía) |

### Reglas del archivo
- **Primera línea (header):** `sku,nombre,categoria,precio_mxn,rango_precio`
- **Ordenamiento:** ascendente por `sku` (orden alfabético/numérico del ID)
- **Separador:** coma (`,`), sin espacios alrededor
- **Decimales:** los valores en `precio_mxn` deben tener exactamente
  2 decimales (usa f-string: `f"{valor:.2f}"`)
- **Sin filas inválidas:** solo aparecen registros que pasaron la validación

### Cómo generarlo paso a paso
1. Filtra solo los registros válidos (los que pasaron la validación del paso 2)
2. Para cada registro: convierte el valor (paso 3), clasifícalo (paso 4)
3. Almacena los resultados en una lista
4. Ordena la lista por ID ascendente
5. Escribe el header seguido de cada registro, una línea por registro

---

## Archivo de Salida 2: `salidas/reporte_resumen.csv`

Este archivo contiene **una fila por cada grupo** (`categoria`), con métricas
agregadas calculadas a partir de los registros válidos.

### Columnas del archivo

| # | Columna | Tipo | Descripción | Cómo calcularlo |
|---|---------|------|-------------|-----------------|
| 1 | `categoria` | texto | Nombre del grupo | La clave del diccionario de agrupación |
| 2 | `conteo` | entero | Cantidad de registros válidos en ese grupo | Contar cuántos registros pertenecen al grupo |
| 3 | `promedio` | decimal | Promedio del valor convertido, 2 decimales | Suma de valores / conteo |
| 4 | `maximo` | decimal | Valor máximo convertido, 2 decimales | El mayor valor del grupo |

### Reglas del archivo
- **Primera línea (header):** `categoria,conteo,promedio,maximo`
- **Ordenamiento principal:** descendente por `conteo` (el grupo con más registros primero)
- **Desempate:** si dos grupos tienen el mismo conteo, orden alfabético por `categoria`
- **Decimales:** `promedio` y `maximo` con exactamente 2 decimales
- **`conteo`** es un entero (sin decimales)

### Cómo generarlo paso a paso
1. Usa un **diccionario** para agrupar: la clave es el valor de `categoria`, el valor
   es otro diccionario con `conteo`, `suma` y `maximo`
2. Recorre todos los registros válidos (ya procesados en el detalle):
   - Si el grupo no existe en el diccionario, créalo con conteo=0, suma=0.0, maximo=-infinito
   - Incrementa el conteo, suma el valor convertido, actualiza el máximo si corresponde
3. Calcula el promedio: `promedio = suma / conteo`
4. Ordena por conteo descendente (y alfabético en caso de empate)
5. Escribe el header seguido de cada grupo

---

## Estructura del Proyecto Requerida

```
examen_2025631038/
├── main.py                    # Punto de entrada: orquesta todo el proceso
├── models/
│   ├── __init__.py            # Puede estar vacío o exportar la clase
│   └── producto.py        # Definición de la clase Producto
├── utils/
│   ├── __init__.py            # Puede estar vacío o exportar funciones
│   ├── io_helpers.py          # Funciones para leer CSV y escribir reportes
│   └── validators.py          # Funciones para validar filas del CSV
├── datos/
│   └── inventario_productos.csv      # Archivo de entrada (proporcionado, NO modificar)
└── salidas/
    ├── reporte_detalle.csv    # Generado por tu programa
    └── reporte_resumen.csv    # Generado por tu programa
```

### Descripción de cada archivo

**`main.py`** — Punto de entrada. Al ejecutar `python main.py` desde la raíz del
proyecto, debe:
1. Leer el archivo de datos usando funciones de `utils/io_helpers.py`
2. Validar cada fila usando funciones de `utils/validators.py`
3. Crear objetos `Producto` para cada registro válido
4. Generar el reporte de detalle y escribirlo en `salidas/reporte_detalle.csv`
5. Generar el reporte de resumen y escribirlo en `salidas/reporte_resumen.csv`

**`models/producto.py`** — Contiene la clase `Producto` (ver sección siguiente).

**`utils/io_helpers.py`** — Contiene al menos:
- Una función para **leer** el archivo CSV y retornar las filas como lista de listas o diccionarios
- Una función para **escribir** un archivo CSV a partir de una lista de datos

**`utils/validators.py`** — Contiene al menos:
- Una función para **validar** si una fila del CSV es válida (número correcto de
  columnas, valor numérico, unidad reconocida)
- Debe retornar `True`/`False` o una tupla `(es_valido, mensaje_error)`

---

## Clase Requerida: `Producto`

La clase `Producto` en `models/producto.py` debe incluir:

- **`__init__(self, ...)`**: Recibe y almacena como atributos: `sku`,
  `nombre`, el valor ya convertido a MXN, y `categoria`
- **`clasificar(self)`**: Método que retorna un string con la clasificación según
  los umbrales definidos (ej: `"Económico"`, `"Accesible"`, etc.)
- **`__str__(self)`**: Retorna una representación legible para el usuario
  (ej: `"PROD-0001 - NombreEjemplo (categoria: GrupoEjemplo) - 37.5 MXN"`)
- **`__repr__(self)`**: Retorna una representación técnica para depuración
  (ej: `"Producto(id='PROD-0001', valor=37.5, clase='Normal')"`)

---

## Ejemplo

### Entrada (primeras filas de `datos/inventario_productos.csv`):
```csv
sku,nombre,precio,moneda,categoria
PROD-0001,Sony WH-1000XM5,7955.53,MXN,Gaming,dato_extra,72
PROD-0002,Xbox Series X,1418.72,USD,Wearables
PROD-0003,Huawei MateBook,1031.72,USD,Wearables
PROD-0004,LG OLED C3,35905.71,MXN,Audio
PROD-0005,Bose QC45,3911.26,MXN,Telefonía
```

### Salida detalle esperada (`salidas/reporte_detalle.csv`):
```csv
sku,nombre,categoria,precio_mxn,rango_precio
PROD-0002,Xbox Series X,Wearables,24827.60,Premium
PROD-0003,Huawei MateBook,Wearables,18055.10,Premium
PROD-0004,LG OLED C3,Audio,35905.71,Lujo
PROD-0005,Bose QC45,Telefonía,3911.26,Accesible
PROD-0006,Dell XPS 15,Wearables,16799.43,Premium
```

### Salida resumen esperada (`salidas/reporte_resumen.csv`):
```csv
categoria,conteo,promedio,maximo
Video,132,20733.43,44143.72
Audio,130,23417.32,44821.37
Fotografía,119,22617.15,43543.68
Gaming,111,22986.01,44693.74
Accesorios,105,23474.52,44408.71
```

---

## Criterios de Evaluación

| Criterio | Puntos | Detalle |
|----------|--------|---------|
| Estructura del proyecto | 15 | Carpetas, archivos, `__init__.py`, imports correctos |
| Clase `Producto` | 20 | `__init__`, `clasificar()`, `__str__`, `__repr__` |
| Validación de datos | 10 | Manejo correcto de filas inválidas |
| Conversión de unidades | 15 | Fórmula correcta, precisión decimal |
| Clasificación | 10 | Umbrales correctos, categorías asignadas |
| Agrupación y métricas | 15 | Conteo, promedio, máximo por grupo |
| Formato de salida | 10 | CSVs con columnas, orden y formato correctos |
| Git | 5 | Mínimo 5 commits descriptivos, `.gitignore` |
| **Total** | **100** | |

> **Nota:** Se verificará automáticamente que el hash SHA-256 del archivo de datos
> coincida con `b4f5d7cec6e4a33962a1a7255d587cf99c4bf6762b5c3b53743ec65f783e7bff`. Si el archivo fue modificado, se aplicará una
> penalización.

---

## Instrucciones de Entrega

1. Crea un repositorio en GitHub llamado `examen1_pcd`
2. Desarrolla tu solución siguiendo la estructura indicada
3. Asegúrate de que tu programa funciona ejecutando: `python main.py`
4. Tu programa debe leer de `datos/inventario_productos.csv` y escribir en `salidas/`
5. Haz **mínimo 5 commits** con mensajes descriptivos
6. Incluye un `.gitignore` apropiado
7. **NO modifiques** el archivo `datos/inventario_productos.csv` (se verificará su integridad)
8. Entrega el enlace a tu repositorio antes de la fecha límite

## Restricciones

- **NO** uses pandas, numpy ni librerías externas (solo biblioteca estándar de Python)
- **NO** copies código de otros compañeros (cada examen tiene datos y umbrales únicos)
- **NO** modifiques el archivo de datos proporcionado
- Tu código debe funcionar con **cualquier** archivo que siga el formato descrito,
  no solo con los datos proporcionados
