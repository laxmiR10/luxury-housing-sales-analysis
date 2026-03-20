import pandas as pd

def clean_ticket_price(df: pd.DataFrame) -> pd.DataFrame:
    """
    Cleans ticket_price_cr column:
    - Removes currency symbols, commas, and 'Cr'
    - Converts to numeric (Crores)
    """

    if "ticket_price_cr" in df.columns:
        df["ticket_price_cr"] = (
            df["ticket_price_cr"]
            .astype(str)
            # FIX: remove encoding artifacts and currency symbols FIRST
            .str.replace("â‚¹", "", regex=False)
            .str.replace("₹", "", regex=False)
            .str.replace(",", "", regex=False)
            .str.replace("Cr", "", regex=False)
            .str.replace("cr", "", regex=False)
            .str.strip()
        )

        df["ticket_price_cr"] = pd.to_numeric(
            df["ticket_price_cr"], errors="coerce"
        )

    return df
