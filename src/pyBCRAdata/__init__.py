"""pyBCRAdata - Cliente Python para las APIs públicas del BCRA."""

from .client import BCRAclient
from .connector import APIConnector

__version__ = "1.0.0"
__author__ = "Diego Mora"

_default_client = BCRAclient()

monetary = _default_client.monetary
currency = _default_client.currency
checks = _default_client.checks
debtors = _default_client.debtors
transparency = _default_client.transparency

__all__ = [
    "BCRAclient",
    "APIConnector",
    "monetary",
    "currency",
    "checks",
    "debtors",
    "transparency",
    "__version__",
]
