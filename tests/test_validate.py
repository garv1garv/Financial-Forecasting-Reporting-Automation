import pandas as pd
from src.validate import validate_frame, ValidationError

def test_validate_pass():
    df = pd.DataFrame({
        "Period":["2025-01"],"Department":["Sales"],"Account":["Total"],
        "Revenue":[1],"COGS":[0.5],"Opex":[0.2]
    })
    assert validate_frame(df,"X") is True

def test_validate_dup():
    df = pd.DataFrame({
        "Period":["2025-01","2025-01"],"Department":["Sales","Sales"],"Account":["Total","Total"],
        "Revenue":[1,1],"COGS":[0.5,0.5],"Opex":[0.2,0.2]
    })
    try:
        validate_frame(df,"X"); assert False
    except ValidationError:
        assert True 