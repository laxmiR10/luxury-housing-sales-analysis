import pandas as pd

TEXT_COLUMNS = [
    "micro_market",
    "project_name",
    "developer_name",
    "configuration",
    "transaction_type",
    "buyer_type",
    "possession_status",
    "sales_channel"
]

def normalize_text_columns(df: pd.DataFrame) -> pd.DataFrame:
    """
    Standardizes text columns:
    - Strips whitespace
    - Title case
    - Replaces empty strings with NaN
    """

    for col in TEXT_COLUMNS:
        if col in df.columns:
            df[col] = (
                df[col]
                .astype(str)
                .str.strip()
                .str.title()
                .replace("Nan", None)
            )

    return df
