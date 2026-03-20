import pandas as pd
import re

import pandas as pd

def add_quarter_fields(df: pd.DataFrame) -> pd.DataFrame:
    """
    purchase_quarter contains dates like 2024-12-31.
    Parse it and derive quarter fields.
    """
    if "purchase_quarter" in df.columns:
        df["purchase_date"] = pd.to_datetime(df["purchase_quarter"], errors="coerce")
        df["purchase_quarter_label"] = df["purchase_date"].dt.to_period("Q").astype(str)
        df["quarter_number"] = df["purchase_date"].dt.quarter
        df["purchase_year"] = df["purchase_date"].dt.year

        print("[VALIDATION] purchase_date nulls:", df["purchase_date"].isna().sum())
        print("[VALIDATION] purchase_date sample:", df["purchase_date"].head(3).tolist())

    return df

def add_booking_flag(df):
    """
    Booking_Flag logic:
    - 1 if transaction_type indicates completed booking
    - 0 otherwise
    """

    booking_keywords = ["sale", "booked", "purchase", "completed"]

    df["booking_flag"] = df["transaction_type"].apply(
        lambda x: 1 if any(k in str(x).lower() for k in booking_keywords) else 0
    )

    return df