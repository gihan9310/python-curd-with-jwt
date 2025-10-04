import logging
from typing import Literal

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    handlers=[
        logging.StreamHandler()   # 👈 ensures console output
    ]
)
#

def create_logger(msg:str, type: Literal["info", "debug", "warning", "error", "critical"]):
    if type=='info':
        logging.info(msg)
    elif type=='debug':
        logging.debug(msg)
    elif type=='warning':
        logging.warning(msg)
    elif type=='error':
        logging.error(msg)