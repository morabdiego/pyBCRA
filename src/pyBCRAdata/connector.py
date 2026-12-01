import logging
from typing import Any, Dict, Optional, Tuple, Union
from urllib.parse import urlencode

import pandas as pd
import requests

from .endpoints import DATE_COLUMNS, EndpointConfig, FLOAT_COLUMNS, INT_COLUMNS

logger = logging.getLogger(__name__)


def build_url(base_url: str, config: EndpointConfig, params: Optional[Dict[str, Any]] = None) -> str:
    params = params or {}
    path = config.path.lstrip("/")

    for key in config.path_params:
        path = path.replace(f"{{{key}}}", str(params[key]))

    if config.optional_path_param and params.get(config.optional_path_param) is not None:
        path = f"{path}/{params[config.optional_path_param]}"

    url = f"{base_url.rstrip('/')}/{path}"
    query = {k: v for k, v in params.items() if k in config.query_params and v is not None}
    return f"{url}?{urlencode(query)}" if query else url


def flatten_dict(d: Dict[str, Any], parent_key: str = "", sep: str = "_") -> Dict[str, Any]:
    items: Dict[str, Any] = {}
    for k, v in d.items():
        key = f"{parent_key}{sep}{k}" if parent_key else k
        if isinstance(v, dict):
            items.update(flatten_dict(v, key, sep))
        elif isinstance(v, list) and not all(isinstance(i, dict) for i in v):
            items[key] = ";".join(map(str, v))
        else:
            items[key] = v
    return items


def _expand_dict_column(df: pd.DataFrame, col: str) -> pd.DataFrame:
    expanded = pd.json_normalize(df[col])
    expanded.columns = [f"{col}_{c}" for c in expanded.columns]
    return pd.concat([df.drop(columns=[col]).reset_index(drop=True), expanded], axis=1)


def _explode_nested_lists(df: pd.DataFrame) -> pd.DataFrame:
    while list_cols := [c for c in df.columns if df[c].apply(lambda x: isinstance(x, list)).any()]:
        col = list_cols[0]
        df = df.explode(col).reset_index(drop=True)
        non_null = df[col].dropna()
        if not non_null.empty and non_null.apply(lambda x: isinstance(x, dict)).all():
            df = _expand_dict_column(df, col)
    return df


def _expand_singleton_dict_lists(df: pd.DataFrame) -> pd.DataFrame:
    for col in list(df.columns):
        if df[col].apply(lambda x: isinstance(x, list) and len(x) == 1 and isinstance(x[0], dict)).all():
            df[col] = df[col].apply(lambda x: x[0])
            df = _expand_dict_column(df, col)
    return df


def assign_column_types(df: pd.DataFrame) -> pd.DataFrame:
    for col in df.columns:
        if col in DATE_COLUMNS:
            df[col] = pd.to_datetime(df[col], errors="coerce")
        elif col in FLOAT_COLUMNS:
            df[col] = pd.to_numeric(df[col], errors="coerce").astype("float64")
        elif col in INT_COLUMNS:
            num = pd.to_numeric(df[col], errors="coerce")
            df[col] = num.astype("int64" if num.notna().all() else "Int64")
    return df


def json_to_dataframe(
    data: Any,
    explode: bool = False,
    strip_prefix: Optional[str] = None,
) -> pd.DataFrame:
    if isinstance(data, dict) and "results" in data:
        data = data["results"]
    if not data:
        return pd.DataFrame()

    records = [data] if isinstance(data, dict) else data
    if not isinstance(records, list):
        return pd.DataFrame()

    df = pd.DataFrame([flatten_dict(item) for item in records])
    if df.empty:
        return df

    df = _explode_nested_lists(df) if explode else _expand_singleton_dict_lists(df)

    if strip_prefix:
        df = df.rename(columns={c: c.removeprefix(strip_prefix) for c in df.columns})

    return assign_column_types(df)


class APIConnector:
    def __init__(self, base_url: str, verify: Union[bool, str] = True, timeout: float = 30.0):
        self.base_url = base_url.rstrip("/")
        self.verify = verify
        self.timeout = timeout
        self.session = requests.Session()

    def connect_to_api(self, url: str) -> Tuple[int, Any]:
        try:
            response = self.session.get(url, verify=self.verify, timeout=self.timeout)
            return response.status_code, response.json()
        except Exception as exc:
            logger.error("Error de conexión (%s): %s", type(exc).__name__, exc)
            return 0, {}

    def fetch_data(
        self,
        url: str,
        explode: bool = False,
        strip_prefix: Optional[str] = None,
    ) -> Union[pd.DataFrame, Dict[str, Any]]:
        status_code, data = self.connect_to_api(url)
        if status_code != 200:
            return data
        try:
            return json_to_dataframe(data, explode=explode, strip_prefix=strip_prefix)
        except Exception as exc:
            logger.error("Error procesando datos: %s", exc)
            return pd.DataFrame()
