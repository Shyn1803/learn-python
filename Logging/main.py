from log_config import setup_logging
import logging

from my_logging import my_logging

setup_logging()

logger = logging.getLogger(__name__)
logger.info("App started")

my_logging()