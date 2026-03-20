import pandas as pd
from src.db.engine import get_engine
from src.db.schema import metadata
from src.config import DATA_CLEAN_PATH, DB_CONFIG

def load_data_to_mysql():
    engine = get_engine()

    # Create table if not exists
    metadata.create_all(engine)

    df = pd.read_csv(DATA_CLEAN_PATH)

    df.to_sql(
        DB_CONFIG["table"],
        con=engine,
        if_exists="replace",
        index=False
    )

    print("Data successfully loaded into MySQL")

if __name__ == "__main__":
    load_data_to_mysql()
