from pyBCRAdata import BCRAclient

client = BCRAclient()

samples = {
    "monetary.variables": client.monetary.variables(limit=5),
    "monetary.series": client.monetary.series(id_variable=1, limit=5),
    "monetary.methodology (list)": client.monetary.methodology(limit=5),
    "monetary.methodology (id=1)": client.monetary.methodology(id_variable=1),
    "currency.currencies": client.currency.currencies(),
    "currency.rates": client.currency.rates(fecha="2024-01-15"),
    "currency.series": client.currency.series(moneda="USD", fechadesde="2024-01-01", fechahasta="2024-01-15"),
    "checks.banks": client.checks.banks(),
    "debtors.debtors": client.debtors.debtors(identificacion="23409233449"),
    "transparency.savings_accounts": client.transparency.savings_accounts(codigoEntidad=11),
    "transparency.fixed_terms": client.transparency.fixed_terms(codigoEntidad=11),
    "transparency.credit_cards": client.transparency.credit_cards(codigoEntidad=11),
}

for name, result in samples.items():
    shape = getattr(result, "shape", type(result).__name__)
    print(f"{name}: {shape}")
