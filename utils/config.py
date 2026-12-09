"""Configuración centralizada del framework de automatización."""

import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
LOGS_DIR = BASE_DIR / "logs"
REPORTS_DIR = BASE_DIR / "reports"
SCREENSHOTS_DIR = REPORTS_DIR / "screenshots"

# Aplicación web (UI)
BASE_URL = "https://www.saucedemo.com"
STANDARD_USER = "standard_user"
PASSWORD = "secret_sauce"

# API pública para pruebas de integración
API_BASE_URL = "https://jsonplaceholder.typicode.com"

# Ejecución de navegador (en CI o con HEADLESS=true corre sin interfaz gráfica)
HEADLESS = (
    os.getenv("HEADLESS", "false").lower() == "true"
    or os.getenv("CI", "false").lower() == "true"
)
DEFAULT_TIMEOUT = 10
API_TIMEOUT = 10
