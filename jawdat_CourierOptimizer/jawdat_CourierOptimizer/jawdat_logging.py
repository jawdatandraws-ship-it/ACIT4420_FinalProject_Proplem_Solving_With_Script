# very simple logging setup
import logging, json, sys
from pathlib import Path

def jawdat_setup_logging(log_path: str):
    # set up a simple structured logger
    logger = logging.getLogger("jawdat_logger")
    logger.setLevel(logging.INFO)
    for h in list(logger.handlers):
        logger.removeHandler(h)
    fh = logging.FileHandler(log_path, encoding="utf-8")
    sh = logging.StreamHandler(sys.stdout)
    fmt = logging.Formatter('%(message)s')
    fh.setFormatter(fmt)
    sh.setFormatter(fmt)
    logger.addHandler(fh)
    logger.addHandler(sh)
    logger.info({"event":"logger_initialized","log_path":str(Path(log_path).resolve())})
    return logger
