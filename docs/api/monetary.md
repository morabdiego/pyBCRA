# Monetary API (v4.0)

La API de Estadísticas Monetarias (`estadisticas/v4.0`) proporciona acceso al catálogo de variables monetarias, series históricas y fichas metodológicas publicadas por el BCRA.

## Método `variables`

```python
client.monetary.variables(
    idVariable=None,
    categoria=None,
    periodicidad=None,
    moneda=None,
    tipoSerie=None,
    unidadExpresion=None,
    limit=None,
    offset=None,
    debug=False,
    json=False,
)
```

Obtiene el listado de variables monetarias disponibles con metadatos, fechas y últimos valores informados.

### Parámetros

| Parámetro | Tipo | Descripción | Requerido |
|-----------|------|-------------|-----------|
| `idVariable` | `int` | Filtra por ID exacto de variable | No |
| `categoria` | `str` | Búsqueda parcial por categoría (ej. `"Principales Variables"`) | No |
| `periodicidad` | `str` | Frecuencia de la serie (`D`, `M`, `T`, etc.) | No |
| `moneda` | `str` | Código de moneda (`ME`, `ML`, `PES`, `DOL`, etc.) | No |
| `tipoSerie` | `str` | Tipo de serie (`Saldos`, `Flujos`, `Tasas`, etc.) | No |
| `unidadExpresion` | `str` | Filtro por unidad de expresión | No |
| `limit` | `int` | Cantidad máxima de registros (máx. 3000) | No |
| `offset` | `int` | Registros a omitir para paginación | No |
| `debug` | `bool` | Devuelve la URL construida en lugar de consultar la API | No |
| `json` | `bool` | Devuelve `(status_code, payload_json)` | No |

### Ejemplo

```python
from pyBCRAdata import monetary

df = monetary.variables(categoria="Principales Variables", periodicidad="D")
print(df[["idVariable", "descripcion", "ultFechaInformada", "ultValorInformado"]].head())
```

## Método `series`

```python
client.monetary.series(
    id_variable,
    desde=None,
    hasta=None,
    limit=None,
    offset=None,
    debug=False,
    json=False,
)
```

Obtiene la serie histórica de una variable monetaria específica. En v4.0, el cliente aplana automáticamente el arreglo `detalle` y devuelve un `pandas.DataFrame` con columnas `idVariable`, `fecha` (`datetime64[ns]`) y `valor` (`float64`).

### Parámetros

| Parámetro | Tipo | Descripción | Requerido |
|-----------|------|-------------|-----------|
| `id_variable` | `int` | ID de la variable a consultar | Sí |
| `desde` | `str` | Fecha de inicio (`YYYY-MM-DD`) | No |
| `hasta` | `str` | Fecha final (`YYYY-MM-DD`) | No |
| `limit` | `int` | Cantidad máxima de registros | No |
| `offset` | `int` | Registros a omitir para paginación | No |
| `debug` | `bool` | Devuelve la URL en lugar de los datos | No |
| `json` | `bool` | Devuelve `(status_code, payload_json)` | No |

### Ejemplo

```python
from pyBCRAdata import monetary

df = monetary.series(id_variable=1, desde="2025-01-01", hasta="2025-12-31")
print(df.head())
```

## Método `methodology`

```python
client.monetary.methodology(
    id_variable=None,
    limit=None,
    offset=None,
    debug=False,
    json=False,
)
```

Obtiene el listado paginado de metodologías (`GET /estadisticas/v4.0/Metodologia`) o, si se especifica `id_variable`, la ficha metodológica puntual de esa variable (`GET /estadisticas/v4.0/Metodologia/{id_variable}`).

### Parámetros

| Parámetro | Tipo | Descripción | Requerido |
|-----------|------|-------------|-----------|
| `id_variable` | `int` | ID de variable para consultar su metodología específica | No |
| `limit` | `int` | Cantidad máxima de registros (solo listado) | No |
| `offset` | `int` | Registros a omitir (solo listado) | No |
| `debug` | `bool` | Devuelve la URL en lugar de los datos | No |
| `json` | `bool` | Devuelve `(status_code, payload_json)` | No |

### Ejemplo

```python
from pyBCRAdata import monetary

# Listado paginado
todas = monetary.methodology(limit=50)

# Ficha puntual de Reservas Internacionales (id=1)
ficha = monetary.methodology(id_variable=1)
print(ficha.loc[0, "detalle"])
```

---

# Monetary API (v4.0 — English Version)

The Monetary Statistics API (`estadisticas/v4.0`) provides access to the BCRA catalog of monetary variables, historical time series, and methodological notes.

## Method `variables`

```python
client.monetary.variables(
    idVariable=None,
    categoria=None,
    periodicidad=None,
    moneda=None,
    tipoSerie=None,
    unidadExpresion=None,
    limit=None,
    offset=None,
    debug=False,
    json=False,
)
```

Retrieves the catalog of available monetary variables with metadata, reporting dates, and latest values.

### Parameters

| Parameter | Type | Description | Required |
|-----------|------|-------------|----------|
| `idVariable` | `int` | Filter by exact variable ID | No |
| `categoria` | `str` | Partial match on category (e.g. `"Principales Variables"`) | No |
| `periodicidad` | `str` | Series frequency (`D`, `M`, `T`, etc.) | No |
| `moneda` | `str` | Currency code (`ME`, `ML`, `PES`, `DOL`, etc.) | No |
| `tipoSerie` | `str` | Series type (`Saldos`, `Flujos`, `Tasas`, etc.) | No |
| `unidadExpresion` | `str` | Expression unit filter | No |
| `limit` | `int` | Maximum number of records (max 3000) | No |
| `offset` | `int` | Number of records to skip for pagination | No |
| `debug` | `bool` | Returns the constructed URL instead of calling the API | No |
| `json` | `bool` | Returns `(status_code, json_payload)` | No |

## Method `series`

```python
client.monetary.series(
    id_variable,
    desde=None,
    hasta=None,
    limit=None,
    offset=None,
    debug=False,
    json=False,
)
```

Retrieves the historical time series for a specific monetary variable. In v4.0, the client automatically expands the nested `detalle` array into a clean `pandas.DataFrame` with `idVariable`, `fecha` (`datetime64[ns]`), and `valor` (`float64`).

### Parameters

| Parameter | Type | Description | Required |
|-----------|------|-------------|----------|
| `id_variable` | `int` | Variable ID to query | Yes |
| `desde` | `str` | Start date (`YYYY-MM-DD`) | No |
| `hasta` | `str` | End date (`YYYY-MM-DD`) | No |
| `limit` | `int` | Maximum number of records | No |
| `offset` | `int` | Records to skip for pagination | No |
| `debug` | `bool` | Returns the URL instead of data | No |
| `json` | `bool` | Returns `(status_code, json_payload)` | No |

## Method `methodology`

```python
client.monetary.methodology(
    id_variable=None,
    limit=None,
    offset=None,
    debug=False,
    json=False,
)
```

Retrieves the paginated list of methodologies (`GET /estadisticas/v4.0/Metodologia`) or, when `id_variable` is provided, the specific methodological sheet (`GET /estadisticas/v4.0/Metodologia/{id_variable}`).

### Example

```python
from pyBCRAdata import monetary

all_notes = monetary.methodology(limit=50)
note = monetary.methodology(id_variable=1)
print(note.loc[0, "detalle"])
```
