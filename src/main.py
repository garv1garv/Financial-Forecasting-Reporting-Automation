import typer
import pandas as pd
from .io import read_csv
from .validate import validate_frame
from .forecast import rolling_growth_forecast
from .consolidate import consolidate
from .report import save_reports

app = typer.Typer(help="Financial Forecasting & Reporting Automation")

@app.command()
def run(
    actuals_path: str = "data/actuals.csv",
    budget_path: str = "data/budget.csv",
    forecast_seed_path: str = "data/forecast_seed.csv"
):
    actuals = read_csv(actuals_path)
    budget = read_csv(budget_path)
    seed = read_csv(forecast_seed_path)
    # validations
    validate_frame(actuals, "Actuals")
    validate_frame(budget, "Budget")
    # Forecast
    forecast = rolling_growth_forecast(actuals, budget, seed)
    # Consolidate
    dfs = consolidate(actuals, budget, forecast)
    dfs["forecast"] = forecast
    # Report
    save_reports(dfs)
    typer.echo("✅ Automation complete. See outputs/ for Excel & chart.")

if __name__ == "__main__":
    app() 