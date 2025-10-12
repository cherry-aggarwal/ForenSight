import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("ufdr")

def log_info(message: str):
    logger.info(message)
