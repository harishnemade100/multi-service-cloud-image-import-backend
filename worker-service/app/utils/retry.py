import time
import logging

def retry(operation, retries=3, backoff=2):
    for attempt in range(1, retries + 1):
        try:
            return operation()
        except Exception as e:
            logging.error(
                f"Retry {attempt}/{retries} failed",
                extra={"error": str(e)}
            )
            if attempt == retries:
                raise
            time.sleep(backoff ** attempt)
