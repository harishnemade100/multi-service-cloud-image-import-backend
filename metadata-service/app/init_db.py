import time
import logging
from sqlalchemy.exc import OperationalError

from .database import engine
from .models import Base

logger = logging.getLogger(__name__)

def init_db(retries: int = 20, delay: int = 5):
    for attempt in range(1, retries + 1):
        try:
            logger.info("Initializing database (attempt %s/%s)", attempt, retries)
            Base.metadata.create_all(bind=engine)
            logger.info("Database initialized successfully")
            return
        except OperationalError as e:
            logger.warning("Database not ready yet: %s", e)
            if attempt == retries:
                logger.error("Database initialization failed after retries")
                raise
            time.sleep(delay)