<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/morabdiego/pyBCRA/main/assets/logo.png">
    <img alt="pyBCRA Logo" src="https://raw.githubusercontent.com/morabdiego/pyBCRA/main/assets/logo_hc.png">
  </picture>
</p>

[![PyPI version](https://img.shields.io/pypi/v/pyBCRAdata.svg?logo=pypi&logoColor=white)](https://badge.fury.io/py/pyBCRAdata)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg?logo=python&logoColor=white)](https://www.python.org/downloads/)
[![License: CC BY-NC 4.0](https://img.shields.io/badge/License-CC%20BY--NC%204.0-lightgrey.svg?logo=creative-commons&logoColor=white)](http://creativecommons.org/licenses/by-nc/4.0/)
[![pandas](https://img.shields.io/badge/pandas-dependency-brightgreen.svg?logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![requests](https://img.shields.io/badge/requests-dependency-blue.svg?logo=python&logoColor=white)](https://docs.python-requests.org/)
[![Argentina](https://img.shields.io/badge/Country-Argentina-blue.svg)](https://www.bcra.gob.ar/)
[![Documentation](https://img.shields.io/badge/docs-GitHub-yellow.svg?logo=github&logoColor=white)](https://github.com/morabdiego/pyBCRA/tree/main/docs)

Cliente Python para acceder a las APIs públicas del Banco Central de la República Argentina (BCRA): **Estadísticas Monetarias (v4.0)**, **Estadísticas Cambiarias**, **Central de Deudores**, **Cheques Denunciados** y **Régimen de Transparencia**.
Diseñado para economistas, analistas y desarrolladores que trabajan con datos macroeconómicos y financieros.

📍 **Repositorio GitHub**: [https://github.com/morabdiego/pyBCRA](https://github.com/morabdiego/pyBCRA)

## 📦 Instalación

```bash
pip install pyBCRAdata
```

Requiere **Python 3.9+**, **requests** y **pandas**. Ver [documentación de instalación](https://github.com/morabdiego/pyBCRA/blob/main/docs/installation/installation.md) para más detalles.

## 📊 Ejemplo Rápido

```python
from pyBCRAdata import monetary, currency, checks, debtors, transparency

# Estadísticas Monetarias v4.0
variables = monetary.variables(categoria="Principales Variables")
reservas = monetary.series(id_variable=1, desde="2025-01-01")
metodologia = monetary.methodology(id_variable=1)

# Estadísticas Cambiarias
cotizacion = currency.rates(fecha="2024-01-15")

# Cheques y Central de Deudores
bancos = checks.banks()
deudas = debtors.debtors(identificacion="20123456789")

# Régimen de Transparencia
plazos_fijos = transparency.fixed_terms(codigoEntidad=11)
tarjetas = transparency.credit_cards()
```

O usando el cliente configurable:

```python
from pyBCRAdata import BCRAclient

client = BCRAclient(timeout=30.0)

# Obtener serie histórica (v4.0)
df = client.monetary.series(id_variable=1, desde="2025-01-01", hasta="2025-03-31")
print(df.head())

# Comparar tasas de plazos fijos por entidad
pf = client.transparency.fixed_terms(codigoEntidad=11)
print(pf.head())
```

## 📚 Documentación

La documentación completa está disponible en la carpeta [docs](https://github.com/morabdiego/pyBCRA/tree/main/docs/) (en español e inglés):

- **[Documentación de Instalación](https://github.com/morabdiego/pyBCRA/blob/main/docs/installation/installation.md)**
- **[Referencia de API](https://github.com/morabdiego/pyBCRA/tree/main/docs/api/)**

### Áreas de datos cubiertas

- **[Estadísticas Monetarias v4.0](https://github.com/morabdiego/pyBCRA/blob/main/docs/api/monetary.md)** — Catálogo con filtros, series históricas y metodologías
- **[Régimen de Transparencia](https://github.com/morabdiego/pyBCRA/blob/main/docs/api/transparency.md)** — Cajas de ahorro, paquetes, plazos fijos, préstamos y tarjetas de crédito
- **[Estadísticas Cambiarias](https://github.com/morabdiego/pyBCRA/blob/main/docs/api/currency.md)** — Divisas, cotizaciones diarias y series históricas
- **[Central de Deudores](https://github.com/morabdiego/pyBCRA/blob/main/docs/api/debtors.md)** — Deudas actuales, historial y cheques rechazados
- **[Cheques Denunciados](https://github.com/morabdiego/pyBCRA/blob/main/docs/api/checks.md)** — Entidades bancarias y cheques denunciados

## 🔑 Acceso a la API

Este cliente interactúa con las APIs públicas del BCRA documentadas en [APIs del Banco Central](https://www.bcra.gob.ar/apis-banco-central/). No requiere token de autenticación.

## 👋 Acerca de

Creado por Diego Mora — Economista y Desarrollador Python.

- [LinkedIn](https://www.linkedin.com/in/morabdiego)
- [GitHub](https://github.com/morabdiego)
- 📧 Email: morabdiego@gmail.com

## 📜 Licencia

Este proyecto está licenciado bajo [Creative Commons Attribution-NonCommercial 4.0 International License](http://creativecommons.org/licenses/by-nc/4.0/).

---

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/morabdiego/pyBCRA/main/assets/logo.png">
    <img alt="pyBCRA Logo" src="https://raw.githubusercontent.com/morabdiego/pyBCRA/main/assets/logo_hc.png">
  </picture>
</p>

Python client to access the public APIs of the Central Bank of the Argentine Republic (BCRA): **Monetary Statistics (v4.0)**, **Exchange Rate Statistics**, **Debtors Central**, **Reported Checks**, and **Transparency Regime**.
Designed for economists, analysts, and developers working with macroeconomic and financial data.

📍 **GitHub Repository**: [https://github.com/morabdiego/pyBCRA](https://github.com/morabdiego/pyBCRA)

## 📦 Installation

```bash
pip install pyBCRAdata
```

Requires **Python 3.9+**, **requests**, and **pandas**. See [installation documentation](https://github.com/morabdiego/pyBCRA/blob/main/docs/installation/installation.md) for more details.

## 📊 Quick Example

```python
from pyBCRAdata import monetary, currency, checks, debtors, transparency

# Monetary Statistics v4.0
variables = monetary.variables(categoria="Principales Variables")
reserves = monetary.series(id_variable=1, desde="2025-01-01")
methodology = monetary.methodology(id_variable=1)

# Exchange Rate Statistics
rates = currency.rates(fecha="2024-01-15")

# Checks and Debtors Central
banks = checks.banks()
debts = debtors.debtors(identificacion="20123456789")

# Transparency Regime
fixed_terms = transparency.fixed_terms(codigoEntidad=11)
credit_cards = transparency.credit_cards()
```

Or using the configurable client:

```python
from pyBCRAdata import BCRAclient

client = BCRAclient(timeout=30.0)

# Fetch historical monetary series (v4.0)
df = client.monetary.series(id_variable=1, desde="2025-01-01", hasta="2025-03-31")
print(df.head())

# Compare fixed-term deposit rates by bank entity
pf = client.transparency.fixed_terms(codigoEntidad=11)
print(pf.head())
```

## 📚 Documentation

Complete documentation is available in [docs](https://github.com/morabdiego/pyBCRA/tree/main/docs/) (in both Spanish and English):

- **[Installation Documentation](https://github.com/morabdiego/pyBCRA/blob/main/docs/installation/installation.md)**
- **[API Reference](https://github.com/morabdiego/pyBCRA/tree/main/docs/api/)**

### Covered Data Areas

- **[Monetary Statistics v4.0](https://github.com/morabdiego/pyBCRA/blob/main/docs/api/monetary.md)** — Filtered catalog, historical series, and methodologies
- **[Transparency Regime](https://github.com/morabdiego/pyBCRA/blob/main/docs/api/transparency.md)** — Savings accounts, product packages, fixed terms, loans, and credit cards
- **[Exchange Rate Statistics](https://github.com/morabdiego/pyBCRA/blob/main/docs/api/currency.md)** — Currencies, daily exchange rates, and historical series
- **[Debtors Central](https://github.com/morabdiego/pyBCRA/blob/main/docs/api/debtors.md)** — Current debts, history, and rejected checks
- **[Reported Checks](https://github.com/morabdiego/pyBCRA/blob/main/docs/api/checks.md)** — Banking entities and reported checks

## 🔑 API Access

This client interacts with the public BCRA APIs documented at [BCRA APIs](https://www.bcra.gob.ar/apis-banco-central/). No authentication token is required.

## 👋 About

Created by Diego Mora — Economist and Python Developer.

- [LinkedIn](https://www.linkedin.com/in/morabdiego)
- [GitHub](https://github.com/morabdiego)
- 📧 Email: morabdiego@gmail.com

## 📜 License

This project is licensed under [Creative Commons Attribution-NonCommercial 4.0 International License](http://creativecommons.org/licenses/by-nc/4.0/).
