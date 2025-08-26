from pydantic import BaseModel, Field
from typing import List
class Settings(BaseModel):
    entity_columns: List[str] = Field(default_factory=lambda: ["Period","Department","Account"])
    value_columns: List[str] = Field(default_factory=lambda: ["Revenue","COGS","Opex"])
    output_dir: str = "outputs"
    report_excel: str = "outputs/consolidated_report.xlsx"
    report_png: str = "outputs/variance_chart.png"
SETTINGS = Settings() 