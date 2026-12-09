"""Sistema de logging compartido para registrar cada ejecución en logs/."""

import logging
from datetime import datetime

from utils.config import LOGS_DIR

_RUN_TIMESTAMP = datetime.now().strftime("%Y%m%d_%H%M%S")
_LOG_FILE = LOGS_DIR / f"ejecucion_{_RUN_TIMESTAMP}.log"
_FILE_HANDLER: logging.Handler | None = None


def _get_file_handler() -> logging.Handler:
    """Crea y reutiliza un único FileHandler por ejecución."""
    global _FILE_HANDLER
    if _FILE_HANDLER is None:
        LOGS_DIR.mkdir(parents=True, exist_ok=True)
        handler = logging.FileHandler(_LOG_FILE, encoding="utf-8")
        handler.setFormatter(
            logging.Formatter("%(asctime)s [%(levelname)s] %(name)s - %(message)s")
        )
        _FILE_HANDLER = handler
    return _FILE_HANDLER


def get_logger(name: str) -> logging.Logger:
    """Devuelve un logger configurado sin duplicar handlers."""
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)
    file_handler = _get_file_handler()
    if file_handler not in logger.handlers:
        logger.addHandler(file_handler)
    return logger
