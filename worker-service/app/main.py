import time
import logging

logging.basicConfig(level=logging.INFO)

def main():
    logging.info("Worker service started and waiting for jobs")

    while True:
        # Placeholder for future queue integration
        time.sleep(30)


if __name__ == "__main__":
    main()
