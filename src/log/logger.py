import logging
import sys

def setup_logger():
    logger = logging.getLogger()

    formatter = logging.Formatter(
        fmt="%(asctime)s - %(levelname)s - %(message)s",
    )

    stream_handler = logging.StreamHandler(sys.stdout)
    stream_handler.setFormatter(formatter)

    logger.handlers = [stream_handler]
    logger.setLevel(logging.INFO)

    return logger

# Usage
logger = setup_logger()