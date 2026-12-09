"""Pruebas automatizadas de autenticación (login y logout) en SauceDemo."""

import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.data_reader import read_csv

LOGIN_CASES = read_csv("login_data.csv")


@pytest.mark.ui
@pytest.mark.parametrize(
    "case",
    [
        pytest.param(
            c,
            marks=pytest.mark.negative if c["expected"] == "error" else (),
            id=f"{c['username'] or 'vacio'}_{c['expected']}",
        )
        for c in LOGIN_CASES
    ],
)
def test_login_data_driven(driver, case):
    """Valida escenarios positivos y negativos de login desde data/login_data.csv."""
    login_page = LoginPage(driver).abrir()
    login_page.login(case["username"], case["password"])

    if case["expected"] == "success":
        assert "/inventory.html" in driver.current_url
        assert InventoryPage(driver).esta_cargada(), (
            f"No cargó el inventario para: {case['description']}"
        )
    else:
        mensaje_actual = login_page.obtener_mensaje_error()
        assert case["message"] in mensaje_actual, (
            f"Se esperaba '{case['message']}' y se obtuvo '{mensaje_actual}'"
        )


@pytest.mark.ui
def test_logout(logged_in_driver):
    """Valida que el usuario pueda cerrar sesión desde el menú lateral."""
    InventoryPage(logged_in_driver).cerrar_sesion()
    assert LoginPage(logged_in_driver).es_boton_login_visible()
