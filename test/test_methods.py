import pandas as pd
import pytest

from pyBCRAdata import BCRAclient

pytestmark = pytest.mark.integration


@pytest.fixture(scope="module")
def client():
    return BCRAclient()


def test_live_monetary_v4(client):
    variables = client.monetary.variables(limit=5)
    assert isinstance(variables, pd.DataFrame) and not variables.empty

    series = client.monetary.series(id_variable=1, limit=5)
    assert isinstance(series, pd.DataFrame) and not series.empty
    assert {"idVariable", "fecha", "valor"}.issubset(series.columns)

    meth_list = client.monetary.methodology(limit=5)
    assert isinstance(meth_list, pd.DataFrame) and not meth_list.empty

    meth_item = client.monetary.methodology(id_variable=1)
    assert isinstance(meth_item, pd.DataFrame) and len(meth_item) == 1


def test_live_currency(client):
    assert not client.currency.currencies().empty
    assert not client.currency.rates(fecha="2024-01-15").empty
    assert not client.currency.series(moneda="USD", fechadesde="2024-01-01", fechahasta="2024-01-15").empty


def test_live_checks_and_debtors(client):
    assert not client.checks.banks().empty
    assert client.checks.reported(codigo_entidad=11, numero_cheque=20377516) is not None
    assert not client.debtors.debtors(identificacion="23409233449").empty


@pytest.mark.parametrize(
    "method",
    [
        "savings_accounts",
        "product_packages",
        "fixed_terms",
        "pledge_loans",
        "mortgage_loans",
        "personal_loans",
        "credit_cards",
    ],
)
def test_live_transparency(client, method):
    df = getattr(client.transparency, method)()
    assert isinstance(df, pd.DataFrame) and not df.empty
    assert "codigoEntidad" in df.columns
