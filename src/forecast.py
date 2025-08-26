import pandas as pd
import numpy as np
from .config import SETTINGS
from .utils import to_period, ensure_numeric

def rolling_growth_forecast(actuals: pd.DataFrame, budget: pd.DataFrame, seed: pd.DataFrame) -> pd.DataFrame:
    a = ensure_numeric(to_period(actuals.copy()))
    b = ensure_numeric(to_period(budget.copy()))
    s = to_period(seed.copy())
    # Compute average monthly growth by Department using Revenue
    a = a.sort_values("Period")
    a["Rev_Growth"] = a.groupby("Department")["Revenue"].pct_change()
    growth = a.groupby("Department")["Rev_Growth"].mean().replace([np.inf, -np.inf], 0).fillna(0)
    # Apply growth to budget baseline for forecast periods
    f = b.merge(growth.rename("AvgGrowth"), on="Department", how="left")
    f["AvgGrowth"] = f["AvgGrowth"].fillna(0)
    f["Forecast_Revenue"] = (f["Revenue"] * (1 + f["AvgGrowth"])) .round(2)
    # Simple COGS and Opex ratios from actuals trailing mean
    a["COGS_Ratio"] = (a["COGS"] / a["Revenue"]).replace([np.inf, -np.inf], 0).fillna(0)
    a["Opex_Ratio"] = (a["Opex"] / a["Revenue"]).replace([np.inf, -np.inf], 0).fillna(0)
    ratios = a.groupby("Department")[ ["COGS_Ratio","Opex_Ratio"] ].mean().fillna(0).reset_index()
    f = f.merge(ratios, on="Department", how="left").fillna(0)
    f["Forecast_COGS"] = (f["Forecast_Revenue"] * f["COGS_Ratio"]).round(2)
    f["Forecast_Opex"] = (f["Forecast_Revenue"] * f["Opex_Ratio"]).round(2)
    # Conform to seed structure
    out = s.drop(columns=[c for c in s.columns if c not in SETTINGS.entity_columns], errors="ignore").copy()
    out = out.merge(f[["Period","Department","Account","Forecast_Revenue","Forecast_COGS","Forecast_Opex"]],
                    on=["Period","Department","Account"], how="left")
    out.rename(columns={"Forecast_Revenue":"Revenue","Forecast_COGS":"COGS","Forecast_Opex":"Opex"}, inplace=True)
    return out 