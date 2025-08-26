import pandas as pd
from pathlib import Path
from .config import SETTINGS
def read_csv(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    return df
def write_excel(dfs: dict, path: str):
    Path(SETTINGS.output_dir).mkdir(parents=True, exist_ok=True)
    with pd.ExcelWriter(path, engine="openpyxl") as xw:
        for name, df in dfs.items():
            df.to_excel(xw, sheet_name=name, index=False) 