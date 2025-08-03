import logging
import sys

logger = logging.getLogger("rofl")
logger.setLevel(logging.INFO)

formatter = logging.Formatter(
    "[%(levelname)s] %(message)s (%(funcName)s, %(filename)s:%(lineno)d)"
)

handler = logging.StreamHandler(sys.stdout)
handler.setFormatter(formatter)

logger.addHandler(handler)
