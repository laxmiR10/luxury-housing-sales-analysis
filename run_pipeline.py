import pandas as pd
from src.cleaning.load_data import load_raw_data
from src.cleaning.standardize_columns import standardize_column_names
from src.cleaning.clean_columns import clean_ticket_price
from src.cleaning.clean_text import normalize_text_columns
from src.cleaning.handle_nulls import handle_missing_values
from src.cleaning.validation import log_nulls, log_basic_stats, log_duplicates
from src.cleaning.feature_engineering import (
    add_booking_flag,
    add_quarter_fields
)

from src.config import DATA_CLEAN_PATH

def main():
    df = load_raw_data()

    df = standardize_column_names(df)

    # After loading + standardizing schema
    print("Raw shape:", df.shape)
    log_nulls(df, ["ticket_price_cr", "unit_size_sqft", "amenity_score"], label="After standardize_column_names")
    log_duplicates(df, "property_id", label="After standardize_column_names")

    df = clean_ticket_price(df)

    log_nulls(df, ["ticket_price_cr"], label="After clean_ticket_price")
    log_basic_stats(df, label="After clean_ticket_price")

    df = normalize_text_columns(df)
    df = handle_missing_values(df)
    df = add_booking_flag(df)
    df = add_quarter_fields(df)


    print("Final shape:", df.shape)
    log_nulls(df, ["ticket_price_cr", "unit_size_sqft", "amenity_score"], label="Final dataset")

    df.to_csv(DATA_CLEAN_PATH, index=False)
    print(f"Cleaned data saved to: {DATA_CLEAN_PATH}")

if __name__ == "__main__":
    main()

