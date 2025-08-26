import pandas as pd
from .config import SETTINGS
from .utils import to_period, ensure_numeric

def consolidate(actuals: pd.DataFrame, budget: pd.DataFrame, forecast: pd.DataFrame) -> dict:
    def _prep(df): return ensure_numeric(to_period(df.copy()))
    a, b, f = _prep(actuals), _prep(budget), _prep(forecast)
    # create totals by Period
    def _agg(df, name): 
        g = df.groupby(["Period","Department"], as_index=False)[["Revenue","COGS","Opex"]].sum()
        g["Type"] = name
        return g
    a_agg, b_agg, f_agg = _agg(a,"Actual"), _agg(b,"Budget"), _agg(f,"Forecast")
    combined = pd.concat([a_agg, b_agg, f_agg], ignore_index=True)
    # Variance (Budget vs Actual) and (Forecast vs Budget) at Department+Period
    pivot = combined.pivot_table(index=["Period","Department"], columns="Type", values=["Revenue","COGS","Opex"], aggfunc="sum").fillna(0)
    pivot.columns = [f"{m}_{t}" for m,t in pivot.columns.to_flat_index()]
    pivot = pivot.reset_index()
    for metric in ["Revenue","COGS","Opex"]:
        pivot[f"{metric}_Var_BvA"] = pivot.get(f"{metric}_Budget",0) - pivot.get(f"{metric}_Actual",0)
        pivot[f"{metric}_Var_FvB"] = pivot.get(f"{metric}_Forecast",0) - pivot.get(f"{metric}_Budget",0)
    totals = combined.groupby(["Period","Type"], as_index=False)[["Revenue","COGS","Opex"]].sum()
    return {"combined": combined, "pivot": pivot, "totals": totals} 