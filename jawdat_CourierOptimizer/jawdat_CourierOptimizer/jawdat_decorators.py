# very simple decorators for timing
import time
from functools import wraps
import logging

def jawdat_timing(func):
    # decorator to time functions
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        logging.getLogger("jawdat_logger").info({"event":"start","func":func.__name__,"ts":start})
        result = func(*args, **kwargs)
        end = time.time()
        logging.getLogger("jawdat_logger").info({"event":"end","func":func.__name__,"ts":end,"elapsed":end-start})
        return result
    return wrapper
