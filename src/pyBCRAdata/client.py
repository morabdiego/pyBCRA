from typing import Any, Dict, Optional, Tuple, Type, Union
import warnings

import pandas as pd
import urllib3

from .connector import APIConnector, build_url
from .endpoints import APIS, BASE_URL, COMMON_PARAMS, EndpointConfig

APIResult = Union[str, pd.DataFrame, Dict[str, Any], Tuple[int, Any]]


class BaseAPI:
    """Base class for BCRA API groups."""

    _endpoints: Dict[str, EndpointConfig] = {}

    def __init__(self, connector: APIConnector):
        self.api_connector = connector

    def _call(self, method_name: str, **kwargs: Any) -> APIResult:
        config = self._endpoints[method_name]

        if missing := config.path_params - kwargs.keys():
            raise ValueError(f"Faltan argumentos requeridos: {', '.join(sorted(missing))}")

        allowed = config.all_api_params | COMMON_PARAMS
        if invalid := set(kwargs) - allowed:
            raise ValueError(
                f"Parámetros inválidos: {', '.join(sorted(invalid))}. "
                f"Permitidos: {', '.join(sorted(allowed))}."
            )

        api_params = {k: v for k, v in kwargs.items() if k in config.all_api_params}
        url = build_url(self.api_connector.base_url, config, api_params)

        if kwargs.get("debug", False):
            return url
        if kwargs.get("json", False):
            return self.api_connector.connect_to_api(url)
        return self.api_connector.fetch_data(
            url, explode=config.explode, strip_prefix=config.strip_prefix
        )


def create_api_class(name: str, endpoints: Dict[str, EndpointConfig]) -> Type[BaseAPI]:
    attrs: Dict[str, Any] = {"_endpoints": endpoints}
    for method_name, config in endpoints.items():
        def _make_method(m_name: str, doc: str):
            def method(self: BaseAPI, **kwargs: Any) -> APIResult:
                return self._call(m_name, **kwargs)
            method.__name__ = m_name
            method.__doc__ = doc
            return method
        attrs[method_name] = _make_method(method_name, config.doc)
    return type(name, (BaseAPI,), attrs)


MonetaryAPI = create_api_class("MonetaryAPI", APIS["monetary"])
CurrencyAPI = create_api_class("CurrencyAPI", APIS["currency"])
ChecksAPI = create_api_class("ChecksAPI", APIS["checks"])
DebtorsAPI = create_api_class("DebtorsAPI", APIS["debtors"])
TransparencyAPI = create_api_class("TransparencyAPI", APIS["transparency"])


class BCRAclient:
    """Cliente principal para las APIs públicas del Banco Central (BCRA)."""

    def __init__(
        self,
        base_url: str = BASE_URL,
        cert_path: Optional[str] = None,
        verify_ssl: bool = True,
        timeout: float = 30.0,
    ):
        if not verify_ssl:
            warnings.warn(
                "Verificación SSL desactivada - no recomendado para producción",
                UserWarning,
                stacklevel=2,
            )
            urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

        verify: Union[bool, str] = cert_path if cert_path else verify_ssl
        connector = APIConnector(base_url=base_url, verify=verify, timeout=timeout)

        self.monetary = MonetaryAPI(connector)
        self.currency = CurrencyAPI(connector)
        self.checks = ChecksAPI(connector)
        self.debtors = DebtorsAPI(connector)
        self.transparency = TransparencyAPI(connector)
