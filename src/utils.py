import pandas as pd

def to_period(df: pd.DataFrame, col="Period") -> pd.DataFrame:
    out = df.copy()
    out[col] = pd.PeriodIndex(out[col], freq="M").astype(str)
    return out

def ensure_numeric(df: pd.DataFrame, cols=None):
    if cols is None:
        cols = ["Revenue", "COGS", "Opex"]
    for c in cols:
        if c in df.columns:
            df[c] = pd.to_numeric(df[c], errors="coerce").fillna(0.0)
    return df 