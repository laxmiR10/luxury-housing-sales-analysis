import pandas as pd

def log_nulls(df: pd.DataFrame, cols: list[str], label: str = "") -> None:
    null_counts = df[cols].isna().sum().sort_values(ascending=False)
    print(f"\n[NULL CHECK] {label}")
    print(null_counts.to_string())

def log_basic_stats(df: pd.DataFrame, label: str = "") -> None:
    print(f"\n[STATS] {label}")
    if "ticket_price_cr" in df.columns:
        s = df["ticket_price_cr"]
        print(
            f"ticket_price_cr -> nulls={s.isna().sum()}, "
            f"min={s.min()}, max={s.max()}, mean={s.mean()}"
        )

def log_duplicates(df: pd.DataFrame, key: str, label: str = "") -> None:
    if key in df.columns:
        dup_count = df.duplicated(subset=[key]).sum()
        print(f"\n[DUP CHECK] {label}  key={key}  duplicates={dup_count}")