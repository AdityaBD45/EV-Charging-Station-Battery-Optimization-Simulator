import pandas as pd
import io
from fastapi import HTTPException


def parse_csv(file_bytes: bytes) -> pd.DataFrame:
    """Parse uploaded CSV bytes into a DataFrame."""
    try:
        df = pd.read_csv(io.BytesIO(file_bytes))
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Failed to parse CSV: {str(e)}")

    required_columns = {"hour", "ev_arrivals"}
    if not required_columns.issubset(df.columns):
        raise HTTPException(
            status_code=400,
            detail=f"CSV must contain columns: {required_columns}. Found: {list(df.columns)}"
        )

    if len(df) != 24:
        raise HTTPException(
            status_code=400,
            detail=f"CSV must contain exactly 24 rows (one per hour). Got {len(df)} rows."
        )

    df = df.sort_values("hour").reset_index(drop=True)
    return df
