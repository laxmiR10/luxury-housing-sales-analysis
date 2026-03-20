import pandas as pd

def handle_missing_values(df):
    if "amenity_score" in df.columns:
        df["amenity_score"] = df["amenity_score"].fillna(
            df["amenity_score"].median()
        )

    if "buyer_comments" in df.columns:
        df["buyer_comments"] = df["buyer_comments"].fillna("No Comments")

    return df

