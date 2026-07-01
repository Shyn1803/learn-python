import logging
import mylib
from warn_error_log import warn_error_log

# formatter = logging.Formatter(
#     "%(asctime)s %(levelname)s %(message)s"
# )

# this configures support write log into terminal
# logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# logger.setLevel(logging.INFO)

# handler = logging.StreamHandler()  # hiện log ra terminal
# handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))

# logger.addHandler(handler)

def my_logging():
    # logging.basicConfig(filename='myapp.log', level=logging.INFO)
    logger.info('Started')
    mylib.do_something()
    logger.info('Finished')
    warn_error_log()
