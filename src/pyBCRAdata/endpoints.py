from dataclasses import dataclass
import re
from typing import Dict, FrozenSet, Optional

BASE_URL = "https://api.bcra.gob.ar"
COMMON_PARAMS: FrozenSet[str] = frozenset({"json", "debug"})

DATE_COLUMNS: FrozenSet[str] = frozenset({
    "fecha", "fechaProcesamiento", "fechaSit1",
    "primerFechaInformada", "ultFechaInformada", "fechaInformacion",
})
FLOAT_COLUMNS: FrozenSet[str] = frozenset({
    "valor", "ultValorInformado", "tipoCotizacion", "tipoPase",
})
INT_COLUMNS: FrozenSet[str] = frozenset({
    "codigoEntidad", "idVariable", "numeroCheque",
})

_PLACEHOLDER_RE = re.compile(r"\{(\w+)\}")


@dataclass(frozen=True)
class EndpointConfig:
    """Declarative definition of a BCRA API endpoint."""

    path: str
    query_params: FrozenSet[str] = frozenset()
    optional_path_param: Optional[str] = None
    explode: bool = False
    strip_prefix: Optional[str] = None
    doc: str = ""

    @property
    def path_params(self) -> FrozenSet[str]:
        return frozenset(_PLACEHOLDER_RE.findall(self.path))

    @property
    def all_api_params(self) -> FrozenSet[str]:
        opt = frozenset({self.optional_path_param}) if self.optional_path_param else frozenset()
        return self.path_params | opt | self.query_params


_TRANSPARENCY_QUERY = frozenset({"codigoEntidad"})

APIS: Dict[str, Dict[str, EndpointConfig]] = {
    "monetary": {
        "variables": EndpointConfig(
            path="estadisticas/v4.0/Monetarias",
            query_params=frozenset({
                "idVariable", "categoria", "periodicidad", "moneda",
                "tipoSerie", "unidadExpresion", "limit", "offset",
            }),
            doc="Obtiene el catálogo de variables monetarias (v4.0) con filtros opcionales.",
        ),
        "series": EndpointConfig(
            path="estadisticas/v4.0/Monetarias/{id_variable}",
            query_params=frozenset({"desde", "hasta", "limit", "offset"}),
            explode=True,
            strip_prefix="detalle_",
            doc="Obtiene la serie histórica de una variable monetaria (v4.0). Requerido: id_variable.",
        ),
        "methodology": EndpointConfig(
            path="estadisticas/v4.0/Metodologia",
            optional_path_param="id_variable",
            query_params=frozenset({"limit", "offset"}),
            doc="Obtiene el listado de metodologías o la ficha metodológica de una variable (id_variable).",
        ),
    },
    "currency": {
        "currencies": EndpointConfig(
            path="estadisticascambiarias/v1.0/Maestros/Divisas",
            doc="Obtiene el listado de divisas disponibles.",
        ),
        "rates": EndpointConfig(
            path="estadisticascambiarias/v1.0/Cotizaciones",
            query_params=frozenset({"fecha"}),
            explode=True,
            doc="Obtiene las cotizaciones de divisas para una fecha (YYYY-MM-DD).",
        ),
        "series": EndpointConfig(
            path="estadisticascambiarias/v1.0/Cotizaciones/{moneda}",
            query_params=frozenset({"fechadesde", "fechahasta", "limit", "offset"}),
            doc="Obtiene la serie histórica de cotizaciones de una moneda. Requerido: moneda.",
        ),
    },
    "checks": {
        "banks": EndpointConfig(
            path="cheques/v1.0/entidades",
            doc="Obtiene el listado de entidades bancarias.",
        ),
        "reported": EndpointConfig(
            path="cheques/v1.0/denunciados/{codigo_entidad}/{numero_cheque}",
            explode=True,
            doc="Consulta si un cheque figura denunciado. Requeridos: codigo_entidad, numero_cheque.",
        ),
    },
    "debtors": {
        "debtors": EndpointConfig(
            path="CentralDeDeudores/v1.0/Deudas/{identificacion}",
            explode=True,
            doc="Obtiene la situación crediticia actual para una identificación (CUIT/CUIL/CDI).",
        ),
        "history": EndpointConfig(
            path="CentralDeDeudores/v1.0/Deudas/Historicas/{identificacion}",
            explode=True,
            doc="Obtiene el historial crediticio de los últimos 24 meses para una identificación.",
        ),
        "rejected": EndpointConfig(
            path="CentralDeDeudores/v1.0/Deudas/ChequesRechazados/{identificacion}",
            doc="Obtiene los cheques rechazados registrados para una identificación.",
        ),
    },
    "transparency": {
        "savings_accounts": EndpointConfig(
            path="transparencia/v1.0/CajasAhorros",
            query_params=_TRANSPARENCY_QUERY,
            doc="Obtiene información de cajas de ahorro del Régimen de Transparencia (opcional: codigoEntidad).",
        ),
        "product_packages": EndpointConfig(
            path="transparencia/v1.0/PaquetesProductos",
            query_params=_TRANSPARENCY_QUERY,
            doc="Obtiene información de paquetes de productos bancarios (opcional: codigoEntidad).",
        ),
        "fixed_terms": EndpointConfig(
            path="transparencia/v1.0/PlazosFijos",
            query_params=_TRANSPARENCY_QUERY,
            doc="Obtiene condiciones y tasas de depósitos a plazo fijo (opcional: codigoEntidad).",
        ),
        "pledge_loans": EndpointConfig(
            path="transparencia/v1.0/Prestamos/Prendarios",
            query_params=_TRANSPARENCY_QUERY,
            doc="Obtiene condiciones de préstamos prendarios (opcional: codigoEntidad).",
        ),
        "mortgage_loans": EndpointConfig(
            path="transparencia/v1.0/Prestamos/Hipotecarios",
            query_params=_TRANSPARENCY_QUERY,
            doc="Obtiene condiciones de préstamos hipotecarios (opcional: codigoEntidad).",
        ),
        "personal_loans": EndpointConfig(
            path="transparencia/v1.0/Prestamos/Personales",
            query_params=_TRANSPARENCY_QUERY,
            doc="Obtiene condiciones de préstamos personales (opcional: codigoEntidad).",
        ),
        "credit_cards": EndpointConfig(
            path="transparencia/v1.0/TarjetasCredito",
            query_params=_TRANSPARENCY_QUERY,
            doc="Obtiene comisiones y tasas de tarjetas de crédito (opcional: codigoEntidad).",
        ),
    },
}
