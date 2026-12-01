# Transparency API (Régimen de Transparencia v1.0)

La API del Régimen de Transparencia (`transparencia/v1.0`) permite consultar comisiones, tasas, montos mínimos y condiciones de productos financieros informados por las entidades al BCRA.

## Métodos disponibles

Todos los métodos aceptan los mismos parámetros opcionales:

| Parámetro | Tipo | Descripción | Requerido |
|-----------|------|-------------|-----------|
| `codigoEntidad` | `int` | Código numérico de la entidad financiera (ej. `11` para Banco Nación) | No |
| `debug` | `bool` | Devuelve la URL construida en lugar de realizar la consulta | No |
| `json` | `bool` | Devuelve `(status_code, payload_json)` | No |

| Método | Endpoint BCRA | Descripción |
|--------|---------------|-------------|
| `savings_accounts` | `transparencia/v1.0/CajasAhorros` | Cajas de ahorro y procesos simplificados |
| `product_packages` | `transparencia/v1.0/PaquetesProductos` | Paquetes de productos y comisiones máximas |
| `fixed_terms` | `transparencia/v1.0/PlazosFijos` | Depósitos a plazo fijo, montos mínimos y TEA |
| `pledge_loans` | `transparencia/v1.0/Prestamos/Prendarios` | Préstamos prendarios, tasas y plazos |
| `mortgage_loans` | `transparencia/v1.0/Prestamos/Hipotecarios` | Préstamos hipotecarios, requisitos y relación cuota/ingreso |
| `personal_loans` | `transparencia/v1.0/Prestamos/Personales` | Préstamos personales, montos, tasas y CFT |
| `credit_cards` | `transparencia/v1.0/TarjetasCredito` | Tarjetas de crédito, comisiones y tasas de financiación |

## Ejemplos de Uso

```python
from pyBCRAdata import transparency, BCRAclient

# Consultar todos los plazos fijos publicados
plazos_fijos = transparency.fixed_terms()

# Filtrar por una entidad específica (ej. Banco de la Nación Argentina = 11)
pf_bna = transparency.fixed_terms(codigoEntidad=11)
cajas_bna = transparency.savings_accounts(codigoEntidad=11)
hipotecarios = transparency.mortgage_loans(codigoEntidad=11)

# Usando el cliente completo
client = BCRAclient()
tarjetas = client.transparency.credit_cards()
personales = client.transparency.personal_loans(codigoEntidad=11)
prendarios = client.transparency.pledge_loans()
paquetes = client.transparency.product_packages(codigoEntidad=11)
```

---

# Transparency API (English Version)

The Transparency Regime API (`transparencia/v1.0`) provides access to fees, interest rates, minimum amounts, and conditions of financial products reported by Argentine banking entities to the BCRA.

## Available Methods

All methods share the same optional parameters:

| Parameter | Type | Description | Required |
|-----------|------|-------------|----------|
| `codigoEntidad` | `int` | Numeric code of the financial entity (e.g. `11` for Banco Nación) | No |
| `debug` | `bool` | Returns the constructed URL instead of calling the API | No |
| `json` | `bool` | Returns `(status_code, json_payload)` | No |

| Method | BCRA Endpoint | Description |
|--------|---------------|-------------|
| `savings_accounts` | `transparencia/v1.0/CajasAhorros` | Savings accounts and simplified due diligence |
| `product_packages` | `transparencia/v1.0/PaquetesProductos` | Product packages and maximum maintenance fees |
| `fixed_terms` | `transparencia/v1.0/PlazosFijos` | Fixed-term deposits, minimum amounts, and TEA rates |
| `pledge_loans` | `transparencia/v1.0/Prestamos/Prendarios` | Pledge loans, rates, and terms |
| `mortgage_loans` | `transparencia/v1.0/Prestamos/Hipotecarios` | Mortgage loans, eligibility, and loan-to-value limits |
| `personal_loans` | `transparencia/v1.0/Prestamos/Personales` | Personal loans, amounts, rates, and total financial cost |
| `credit_cards` | `transparencia/v1.0/TarjetasCredito` | Credit cards, administration/renewal fees, and financing rates |

## Usage Examples

```python
from pyBCRAdata import transparency, BCRAclient

# Retrieve all published fixed-term deposits
fixed_terms = transparency.fixed_terms()

# Filter by a specific bank entity (e.g. Banco Nación = 11)
bna_pf = transparency.fixed_terms(codigoEntidad=11)
bna_savings = transparency.savings_accounts(codigoEntidad=11)
mortgages = transparency.mortgage_loans(codigoEntidad=11)

# Using the full client
client = BCRAclient()
cards = client.transparency.credit_cards()
personal = client.transparency.personal_loans(codigoEntidad=11)
pledge = client.transparency.pledge_loans()
packages = client.transparency.product_packages(codigoEntidad=11)
```
