import logging
import sys
import os

# Ensure logs directory exists programmatically as a failsafe
if not os.path.exists("logs"):
    os.makedirs("logs")

# Formatter
log_format = logging.Formatter("[%(asctime)s] [%(levelname)s] %(message)s", datefmt="%Y-%m-%d %H:%M:%S")

def setup_logger(name: str = "ts_app"):
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)

    # Prevent duplicate logs if re-imported
    if logger.handlers:
        return logger

    # 1. File Handler (Persistent logs)
    file_handler = logging.FileHandler("logs/debug.log")
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(log_format)

    # 2. Console Handler (Live output)
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(log_format)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger

logger = setup_logger()