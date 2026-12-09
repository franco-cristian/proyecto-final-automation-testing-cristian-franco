"""Utilidades para leer fuentes externas de datos de prueba (CSV y JSON)."""

import csv
import json
from typing import Any

from utils.config import DATA_DIR


def read_csv(filename: str) -> list[dict[str, str]]:
    """Lee un archivo CSV dentro de data/ y retorna una lista de diccionarios."""
    file_path = DATA_DIR / filename
    with open(file_path, newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def read_json(filename: str) -> Any:
    """Lee un archivo JSON dentro de data/ y retorna su contenido deserializado."""
    file_path = DATA_DIR / filename
    with open(file_path, encoding="utf-8") as file:
        return json.load(file)
