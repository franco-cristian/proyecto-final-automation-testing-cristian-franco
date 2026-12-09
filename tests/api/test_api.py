"""Pruebas automatizadas de API REST con Requests sobre JSONPlaceholder."""

import pytest
import requests

from utils.config import API_BASE_URL, API_TIMEOUT
from utils.logger import get_logger

log = get_logger("api")
MAX_RESPONSE_SECONDS = 3.0


def _request(method: str, path: str, **kwargs) -> requests.Response:
    """Ejecuta una petición HTTP con timeout centralizado y logging."""
    url = f"{API_BASE_URL}{path}"
    log.info("Petición %s %s", method.upper(), url)
    response = requests.request(method, url, timeout=API_TIMEOUT, **kwargs)
    log.info(
        "Respuesta %s %s -> status=%s (%.3fs)",
        method.upper(),
        url,
        response.status_code,
        response.elapsed.total_seconds(),
    )
    return response


@pytest.mark.api
def test_get_post_ok():
    """Valida una petición GET exitosa verificando status, headers, esquema y tiempo."""
    response = _request("get", "/posts/1")

    assert response.status_code == 200
    assert "application/json" in response.headers.get("Content-Type", "")

    body = response.json()
    assert isinstance(body, dict)
    assert {"userId", "id", "title", "body"}.issubset(body.keys())
    assert body["id"] == 1
    assert isinstance(body["title"], str) and len(body["title"]) > 0
    assert response.elapsed.total_seconds() < MAX_RESPONSE_SECONDS


@pytest.mark.api
@pytest.mark.negative
def test_get_post_not_found():
    """Escenario negativo: verifica respuesta 404 al consultar un recurso inexistente."""
    response = _request("get", "/posts/99999")

    assert response.status_code == 404
    assert "application/json" in response.headers.get("Content-Type", "")
    assert response.json() == {}
    assert response.elapsed.total_seconds() < MAX_RESPONSE_SECONDS


@pytest.mark.api
def test_create_post():
    """Valida creación de un recurso mediante POST y consistencia del payload."""
    payload = {
        "title": "Automatización QA con Pytest",
        "body": "Prueba de creación de recurso mediante Requests",
        "userId": 1,
    }
    response = _request("post", "/posts", json=payload)

    assert response.status_code == 201
    assert "application/json" in response.headers.get("Content-Type", "")

    body = response.json()
    assert body["title"] == payload["title"]
    assert body["body"] == payload["body"]
    assert body["userId"] == payload["userId"]
    assert isinstance(body.get("id"), int)
    assert response.elapsed.total_seconds() < MAX_RESPONSE_SECONDS


@pytest.mark.api
def test_update_post():
    """Valida actualización completa de un recurso mediante PUT."""
    payload = {
        "id": 1,
        "title": "Título actualizado",
        "body": "Contenido actualizado desde test automatizado",
        "userId": 1,
    }
    response = _request("put", "/posts/1", json=payload)

    assert response.status_code == 200
    assert "application/json" in response.headers.get("Content-Type", "")

    body = response.json()
    assert body["id"] == payload["id"]
    assert body["title"] == payload["title"]
    assert body["body"] == payload["body"]
    assert response.elapsed.total_seconds() < MAX_RESPONSE_SECONDS


@pytest.mark.api
def test_delete_post():
    """Valida eliminación de un recurso existente mediante DELETE."""
    response = _request("delete", "/posts/1")

    assert response.status_code == 200
    assert response.json() == {}
    assert response.elapsed.total_seconds() < MAX_RESPONSE_SECONDS


@pytest.mark.api
def test_chained_user_and_posts():
    """Encadenamiento: obtiene un usuario y usa su id para consultar sus publicaciones."""
    user_response = _request("get", "/users/1")
    assert user_response.status_code == 200
    user_data = user_response.json()
    assert "id" in user_data and "email" in user_data

    user_id = user_data["id"]
    posts_response = _request("get", "/posts", params={"userId": user_id})
    assert posts_response.status_code == 200

    posts = posts_response.json()
    assert isinstance(posts, list) and len(posts) > 0
    assert all(post["userId"] == user_id for post in posts)
