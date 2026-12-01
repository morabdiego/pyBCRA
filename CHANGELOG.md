# Changelog

Todos los cambios relevantes de `pyBCRAdata` se documentan en este archivo.

## [1.0.0] - 2026-12-01

### Agregado
- **Estadísticas Monetarias v4.0 (`estadisticas/v4.0`)**:
  - Soporte para filtros en `monetary.variables()` (`idVariable`, `categoria`, `periodicidad`, `moneda`, `tipoSerie`, `unidadExpresion`, `limit`, `offset`).
  - Aplanado automático del arreglo `detalle` en `monetary.series()` devolviendo columnas limpias (`idVariable`, `fecha`, `valor`).
  - Nuevo método `monetary.methodology()` para listar metodologías o consultar la ficha metodológica de una variable (`id_variable`).
- **Régimen de Transparencia v1.0 (`transparencia/v1.0`)**:
  - Nueva API `transparency` (disponible en `BCRAclient.transparency` y `from pyBCRAdata import transparency`) con 7 métodos: `savings_accounts`, `product_packages`, `fixed_terms`, `pledge_loans`, `mortgage_loans`, `personal_loans` y `credit_cards`, todos con filtro opcional `codigoEntidad`.
- **Tests unitarios determinísticos** (`test/test_unit.py`) con cobertura del 98% sin dependencia de red, y tests de integración separados (`@pytest.mark.integration`).
- Documentación completa bilingüe (ES/EN) para `transparency` y actualización de `monetary` v4.0.

### Cambiado
- **SSL por defecto**: `BCRAclient` usa ahora `verify=True` (bundle de certificados del sistema / `certifi`) en lugar de un `ca.pem` embebido, evitando errores de verificación al rotar certificados del BCRA. `cert_path` sigue disponible como override opcional.
- **Conexión HTTP**: reutilización de `requests.Session()` con `timeout` configurable (`30.0s` por defecto).
- **Refactorización interna (`/ub-mode`)**: unificación de endpoints en un único registro declarativo (`endpoints.py`), generación de métodos en tiempo de clase, funciones puras de transformación y reducción de la base de código fuente.
- Versión mínima de Python actualizada a `>=3.9`.

### Eliminado
- Dependencias sin uso (`pydantic`, `typing-extensions`) de `pyproject.toml`.
- Certificado estático obsoleto `src/pyBCRAdata/cert/ca.pem` y archivo duplicado `api_docs.json`.
