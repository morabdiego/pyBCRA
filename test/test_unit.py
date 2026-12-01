import warnings
import pandas as pd
import pytest
import requests

import pyBCRAdata
from pyBCRAdata import BCRAclient, monetary, currency, checks, debtors


# --- Fixtures con payloads reales del BCRA ---

MONETARY_VARIABLES_PAYLOAD = {
    "status": 200,
    "metadata": {"resultset": {"count": 1, "offset": 0, "limit": 1000}},
    "results": [
        {
            "idVariable": 1,
            "descripcion": "Reservas internacionales",
            "categoria": "Principales Variables",
            "tipoSerie": "Saldos",
            "periodicidad": "D",
            "unidadExpresion": "En millones de USD",
            "moneda": "ME",
            "primerFechaInformada": "1996-01-03",
            "ultFechaInformada": "2026-11-26",
            "ultValorInformado": 48733.0,
        }
    ],
}

MONETARY_SERIES_V4_PAYLOAD = {
    "status": 200,
    "metadata": {"resultset": {"count": 2, "offset": 0, "limit": 2}},
    "results": [
        {
            "idVariable": 1,
            "detalle": [
                {"fecha": "2026-11-26", "valor": 48733.0},
                {"fecha": "2026-11-25", "valor": 48748.0},
            ],
        }
    ],
}

MONETARY_METHODOLOGY_LIST_PAYLOAD = {
    "status": 200,
    "metadata": {"resultset": {"count": 1, "offset": 0, "limit": 10}},
    "results": [{"id": 1, "detalle": "Metodología de Reservas Internacionales."}],
}

MONETARY_METHODOLOGY_ITEM_PAYLOAD = {
    "status": 200,
    "results": {"id": 1, "detalle": "Metodología de Reservas Internacionales."},
}

CURRENCY_RATES_PAYLOAD = {
    "status": 200,
    "results": {
        "fecha": "2024-01-15",
        "detalle": [
            {"codigoMoneda": "USD", "descripcion": "Dolar", "tipoPase": 1.0, "tipoCotizacion": 817.5},
            {"codigoMoneda": "EUR", "descripcion": "Euro", "tipoPase": 1.09, "tipoCotizacion": 891.0},
        ],
    },
}

TRANSPARENCY_PLAZOS_FIJOS_PAYLOAD = {
    "status": 200,
    "results": [
        {
            "codigoEntidad": 11,
            "descripcionEntidad": "BANCO DE LA NACION ARGENTINA",
            "fechaInformacion": "2026-11-20",
            "denominacion": "Pesos",
            "montoMinimoInvertir": 1500,
            "plazoMinimoInvertirDias": 30,
            "tasaEfectivaAnualMinima": 32.5,
        }
    ],
}


def _mock_response(status_code=200, payload=None):
    class DummyResponse:
        def __init__(self):
            self.status_code = status_code

        def json(self):
            return payload if payload is not None else {}

    return DummyResponse()


@pytest.fixture
def client():
    return BCRAclient()


# --- 1. Exports, versión y SSL ---

def test_package_exports_and_version():
    assert pyBCRAdata.__version__ == "1.0.0"
    assert hasattr(pyBCRAdata, "transparency")
    assert pyBCRAdata.monetary is pyBCRAdata._default_client.monetary
    assert pyBCRAdata.transparency is pyBCRAdata._default_client.transparency


def test_ssl_defaults_to_system_verify_and_supports_override():
    default_client = BCRAclient()
    assert default_client.monetary.api_connector.verify is True

    custom_client = BCRAclient(cert_path="/custom/ca.pem")
    assert custom_client.monetary.api_connector.verify == "/custom/ca.pem"

    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        insecure_client = BCRAclient(verify_ssl=False)
        assert insecure_client.monetary.api_connector.verify is False
        assert len(caught) == 1


# --- 2. URLs y parámetros de Estadísticas Monetarias v4.0 ---

def test_monetary_v4_variables_url(client):
    url = client.monetary.variables(
        categoria="Principales",
        periodicidad="D",
        moneda="ME",
        limit=50,
        offset=10,
        debug=True,
    )
    assert url.startswith("https://api.bcra.gob.ar/estadisticas/v4.0/Monetarias?")
    assert "categoria=Principales" in url
    assert "periodicidad=D" in url
    assert "moneda=ME" in url
    assert "limit=50" in url
    assert "offset=10" in url


def test_monetary_v4_series_url(client):
    url = client.monetary.series(
        id_variable=1,
        desde="2026-01-01",
        hasta="2026-01-31",
        limit=100,
        offset=0,
        debug=True,
    )
    assert url.startswith("https://api.bcra.gob.ar/estadisticas/v4.0/Monetarias/1?")
    assert "desde=2026-01-01" in url
    assert "hasta=2026-01-31" in url


def test_monetary_v4_methodology_urls(client):
    list_url = client.monetary.methodology(limit=20, offset=5, debug=True)
    assert list_url.startswith("https://api.bcra.gob.ar/estadisticas/v4.0/Metodologia?")
    assert "limit=20" in list_url
    assert "offset=5" in list_url

    item_url = client.monetary.methodology(id_variable=1, debug=True)
    assert item_url == "https://api.bcra.gob.ar/estadisticas/v4.0/Metodologia/1"


# --- 3. URLs de Régimen de Transparencia v1.0 ---

@pytest.mark.parametrize(
    "method,expected_path",
    [
        ("savings_accounts", "CajasAhorros"),
        ("product_packages", "PaquetesProductos"),
        ("fixed_terms", "PlazosFijos"),
        ("pledge_loans", "Prestamos/Prendarios"),
        ("mortgage_loans", "Prestamos/Hipotecarios"),
        ("personal_loans", "Prestamos/Personales"),
        ("credit_cards", "TarjetasCredito"),
    ],
)
def test_transparency_urls(client, method, expected_path):
    fn = getattr(client.transparency, method)
    assert fn(debug=True) == f"https://api.bcra.gob.ar/transparencia/v1.0/{expected_path}"
    assert fn(codigoEntidad=11, debug=True) == (
        f"https://api.bcra.gob.ar/transparencia/v1.0/{expected_path}?codigoEntidad=11"
    )


# --- 4. URLs de APIs existentes (no regresión) ---

def test_existing_apis_urls(client):
    assert client.currency.currencies(debug=True) == (
        "https://api.bcra.gob.ar/estadisticascambiarias/v1.0/Maestros/Divisas"
    )
    assert client.currency.rates(fecha="2024-01-15", debug=True) == (
        "https://api.bcra.gob.ar/estadisticascambiarias/v1.0/Cotizaciones?fecha=2024-01-15"
    )
    assert client.currency.series(moneda="USD", fechadesde="2024-01-01", debug=True) == (
        "https://api.bcra.gob.ar/estadisticascambiarias/v1.0/Cotizaciones/USD?fechadesde=2024-01-01"
    )
    assert client.checks.banks(debug=True) == "https://api.bcra.gob.ar/cheques/v1.0/entidades"
    assert client.checks.reported(codigo_entidad=11, numero_cheque=123, debug=True) == (
        "https://api.bcra.gob.ar/cheques/v1.0/denunciados/11/123"
    )
    assert client.debtors.debtors(identificacion="20123456789", debug=True) == (
        "https://api.bcra.gob.ar/CentralDeDeudores/v1.0/Deudas/20123456789"
    )
    assert client.debtors.history(identificacion="20123456789", debug=True) == (
        "https://api.bcra.gob.ar/CentralDeDeudores/v1.0/Deudas/Historicas/20123456789"
    )
    assert client.debtors.rejected(identificacion="20123456789", debug=True) == (
        "https://api.bcra.gob.ar/CentralDeDeudores/v1.0/Deudas/ChequesRechazados/20123456789"
    )


# --- 5. Validación en el borde ---

def test_missing_required_arg_raises(client):
    with pytest.raises(ValueError, match="Faltan argumentos requeridos"):
        client.monetary.series()


def test_invalid_param_raises(client):
    with pytest.raises(ValueError, match="Parámetros inválidos"):
        client.transparency.fixed_terms(parametro_invalido=123)


# --- 6. Transformación de datos y tipos (sin red) ---

def test_monetary_series_v4_explodes_detalle_with_clean_columns(client, monkeypatch):
    monkeypatch.setattr(
        client.monetary.api_connector.session,
        "get",
        lambda url, **kw: _mock_response(200, MONETARY_SERIES_V4_PAYLOAD),
    )
    df = client.monetary.series(id_variable=1)
    assert isinstance(df, pd.DataFrame)
    assert len(df) == 2
    assert set(df.columns) == {"idVariable", "fecha", "valor"}
    assert pd.api.types.is_datetime64_any_dtype(df["fecha"])
    assert pd.api.types.is_float_dtype(df["valor"])
    assert df["valor"].tolist() == [48733.0, 48748.0]


def test_monetary_variables_v4_types(client, monkeypatch):
    monkeypatch.setattr(
        client.monetary.api_connector.session,
        "get",
        lambda url, **kw: _mock_response(200, MONETARY_VARIABLES_PAYLOAD),
    )
    df = client.monetary.variables()
    assert len(df) == 1
    assert pd.api.types.is_datetime64_any_dtype(df["primerFechaInformada"])
    assert pd.api.types.is_datetime64_any_dtype(df["ultFechaInformada"])
    assert pd.api.types.is_float_dtype(df["ultValorInformado"])


def test_monetary_methodology_list_and_item(client, monkeypatch):
    monkeypatch.setattr(
        client.monetary.api_connector.session,
        "get",
        lambda url, **kw: _mock_response(200, MONETARY_METHODOLOGY_LIST_PAYLOAD),
    )
    df_list = client.monetary.methodology()
    assert len(df_list) == 1
    assert df_list.loc[0, "id"] == 1

    monkeypatch.setattr(
        client.monetary.api_connector.session,
        "get",
        lambda url, **kw: _mock_response(200, MONETARY_METHODOLOGY_ITEM_PAYLOAD),
    )
    df_item = client.monetary.methodology(id_variable=1)
    assert len(df_item) == 1
    assert "Reservas" in df_item.loc[0, "detalle"]


def test_currency_rates_explodes_detalle(client, monkeypatch):
    monkeypatch.setattr(
        client.currency.api_connector.session,
        "get",
        lambda url, **kw: _mock_response(200, CURRENCY_RATES_PAYLOAD),
    )
    df = client.currency.rates(fecha="2024-01-15")
    assert len(df) == 2
    assert "detalle_codigoMoneda" in df.columns
    assert pd.api.types.is_datetime64_any_dtype(df["fecha"])


def test_transparency_fixed_terms_dataframe(client, monkeypatch):
    monkeypatch.setattr(
        client.transparency.api_connector.session,
        "get",
        lambda url, **kw: _mock_response(200, TRANSPARENCY_PLAZOS_FIJOS_PAYLOAD),
    )
    df = client.transparency.fixed_terms(codigoEntidad=11)
    assert len(df) == 1
    assert df.loc[0, "codigoEntidad"] == 11
    assert pd.api.types.is_datetime64_any_dtype(df["fechaInformacion"])


def test_json_mode_and_http_error_and_network_error(client, monkeypatch):
    monkeypatch.setattr(
        client.monetary.api_connector.session,
        "get",
        lambda url, **kw: _mock_response(200, MONETARY_VARIABLES_PAYLOAD),
    )
    status, raw = client.monetary.variables(json=True)
    assert status == 200
    assert raw["results"][0]["idVariable"] == 1

    monkeypatch.setattr(
        client.monetary.api_connector.session,
        "get",
        lambda url, **kw: _mock_response(404, {"status": 404, "errorMessages": ["Not found"]}),
    )
    err = client.monetary.variables()
    assert isinstance(err, dict)
    assert err["status"] == 404

    def _boom(url, **kw):
        raise requests.exceptions.ConnectionError("network down")

    monkeypatch.setattr(client.monetary.api_connector.session, "get", _boom)
    res = client.monetary.variables()
    assert res == {}


def test_docstrings_are_attached():
    assert "variables monetarias" in (monetary.variables.__doc__ or "").lower()
    assert "metodol" in (monetary.methodology.__doc__ or "").lower()
    assert "plazo fijo" in (pyBCRAdata.transparency.fixed_terms.__doc__ or "").lower()


def test_connector_edge_cases():
    from pyBCRAdata.connector import flatten_dict, json_to_dataframe

    assert flatten_dict({"a": {"b": 1}, "tags": ["x", "y"]}) == {"a_b": 1, "tags": "x;y"}
    assert json_to_dataframe({"results": []}).empty
    assert json_to_dataframe("invalid").empty

    singleton_df = json_to_dataframe({"results": [{"id": 1, "meta": [{"k": "v"}]}]})
    assert list(singleton_df.columns) == ["id", "meta_k"]
    assert singleton_df.loc[0, "meta_k"] == "v"

    nullable_int_df = json_to_dataframe({"results": [{"idVariable": 1}, {"idVariable": None}]})
    assert str(nullable_int_df["idVariable"].dtype) == "Int64"

