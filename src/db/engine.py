from sqlalchemy import create_engine
from src.config import DB_CONFIG

def get_engine():
    user = DB_CONFIG["user"]
    password = DB_CONFIG["password"]
    host = DB_CONFIG["host"]
    port = DB_CONFIG["port"]
    db = DB_CONFIG["name"]

    connection_url = (
        f"mysql+pymysql://{user}:{password}@{host}:{port}/{db}"
    )

    engine = create_engine(connection_url)
    return engine
