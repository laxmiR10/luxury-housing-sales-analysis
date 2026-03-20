import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Paths
DATA_RAW_PATH = os.path.join(BASE_DIR, os.getenv("DATA_RAW_PATH"))
DATA_CLEAN_PATH = os.path.join(BASE_DIR, os.getenv("DATA_CLEAN_PATH"))
LOG_PATH = os.path.join(BASE_DIR, os.getenv("LOG_PATH"))

# Database
DB_CONFIG = {
    "type": os.getenv("DB_TYPE"),
    "host": os.getenv("DB_HOST"),
    "port": os.getenv("DB_PORT"),
    "name": os.getenv("DB_NAME"),
    "user": os.getenv("DB_USER"),
    # 🔐 using system environment variable
    "password": os.getenv("LHSAB_DB_PASSWORD"),
    "table": os.getenv("DB_TABLE")
}

