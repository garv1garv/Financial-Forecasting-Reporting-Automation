import pandas as pd
from src.consolidate import consolidate

def test_consolidate_keys():
    a = pd.DataFrame({
        "Period":["2024-12"],"Department":["Sales"],"Account":["Total"],
        "Revenue":[100],"COGS":[50],"Opex":[20]
    })
    b = pd.DataFrame({
        "Period":["2025-01"],"Department":["Sales"],"Account":["Total"],
        "Revenue":[120],"COGS":[60],"Opex":[22]
    })
    f = pd.DataFrame({
        "Period":["2025-01"],"Department":["Sales"],"Account":["Total"],
        "Revenue":[125],"COGS":[62],"Opex":[23]
    })
    dfs = consolidate(a,b,f)
    assert "pivot" in dfs and "totals" in dfs and "combined" in dfs 