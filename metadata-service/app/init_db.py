import time
import logging
from sqlalchemy.exc import OperationalError

from shared.db.database import engine, Base
from shared.db import models  # important

logger = logging.getLogger(__name__)

def init_db(max_retries: int = 10, delay: int = 3):
    for attempt in range(1, max_retries + 1):
        try:
            logger.info(f"Connecting to DB (attempt {attempt})...")
            Base.metadata.create_all(bind=engine)
            logger.info("Database initialized successfully")
            return
        except OperationalError as e:
            logger.warning(f"DB not ready yet: {e}")
            time.sleep(delay)

    raise RuntimeError("Database never became ready")
