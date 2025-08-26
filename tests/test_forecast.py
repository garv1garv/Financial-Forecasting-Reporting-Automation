import pandas as pd
from src.forecast import rolling_growth_forecast

def test_forecast_shape():
    actuals = pd.DataFrame({
        "Period":["2024-10","2024-11","2024-12"],"Department":["Sales","Sales","Sales"],"Account":["Total","Total","Total"],
        "Revenue":[100,110,105],"COGS":[50,55,52],"Opex":[20,21,21]
    })
    budget = pd.DataFrame({
        "Period":["2025-01","2025-02"],"Department":["Sales","Sales"],"Account":["Total","Total"],
        "Revenue":[120,121],"COGS":[60,60.5],"Opex":[22,22.2]
    })
    seed = pd.DataFrame({
        "Period":["2025-01","2025-02"],"Department":["Sales","Sales"],"Account":["Total","Total"],
        "Revenue":[None,None],"COGS":[None,None],"Opex":[None,None]
    })
    f = rolling_growth_forecast(actuals,budget,seed)
    assert set(["Revenue","COGS","Opex"]).issubset(f.columns)
    assert len(f)==2 