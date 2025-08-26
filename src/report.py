import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
from .config import SETTINGS
from .io import write_excel

def save_reports(dfs: dict):
    write_excel(dfs, SETTINGS.report_excel)
    # Simple chart: Total Revenue by Type over Period
    totals = dfs["totals"]
    pivot = totals.pivot(index="Period", columns="Type", values="Revenue").fillna(0)
    ax = pivot.plot(marker="o")
    ax.set_title("Total Revenue by Type")
    ax.set_xlabel("Period")
    ax.set_ylabel("Revenue")
    fig = ax.get_figure()
    Path(SETTINGS.output_dir).mkdir(parents=True, exist_ok=True)
    fig.savefig(SETTINGS.report_png, bbox_inches="tight")
    plt.close(fig) 