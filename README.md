# Financial Forecasting & Reporting Automation
IBM Planning Analytics–style automation using Python. Features:
- Data loading & validation
- Rolling-growth forecasting
- Consolidation (Actual vs Budget vs Forecast)
- Automated Excel report + variance chart
- CLI via Typer, tests via pytest

## Quickstart
```bash
make all   # creates venv, installs deps, runs tests, executes pipeline
# or run manually:
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python -m src.main run
``` 