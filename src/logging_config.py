import logging
import os
from src.config import LOG_PATH

def setup_logging():
    os.makedirs(os.path.dirname(LOG_PATH), exist_ok=True)

    logging.basicConfig(
        filename=LOG_PATH,
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s"
    )

    logging.getLogger().addHandler(logging.StreamHandler())
