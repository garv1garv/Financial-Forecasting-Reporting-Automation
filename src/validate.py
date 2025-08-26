import pandas as pd
from .config import SETTINGS
class ValidationError(Exception): ...
def _require_columns(df: pd.DataFrame, cols: list, name: str):
    missing = [c for c in cols if c not in df.columns]
    if missing: raise ValidationError(f"{name} missing columns: {missing}")
def validate_frame(df: pd.DataFrame, name: str):
    _require_columns(df, SETTINGS.entity_columns + SETTINGS.value_columns, name)
    if df[SETTINGS.entity_columns].isnull().any().any():
        raise ValidationError(f"{name} has nulls in key columns")
    if df.duplicated(subset=SETTINGS.entity_columns).any():
        raise ValidationError(f"{name} has duplicate keys")
    return True 