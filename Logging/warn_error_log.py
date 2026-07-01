import logging

def warn_error_log():
    logger = logging.getLogger(__name__)
    logger.warning("This is a warning message")
    logger.error("This is an error message")
    logger.debug("This is a debug message")
    logger.info("This is an info message")
    logger.critical("This is a critical message")
    
    name = "Shyn"
    logger.info("User %s logged in", name)