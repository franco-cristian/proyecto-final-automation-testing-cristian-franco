"""Pruebas automatizadas E2E del proceso de checkout en SauceDemo."""

import pytest

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from utils.data_reader import read_json

CHECKOUT_DATA = read_json("checkout_data.json")
PRODUCTS = read_json("products.json")


def _iniciar_checkout_con_productos(driver, nombres_productos: list[str]) -> CheckoutPage:
    """Prepara el carrito con los productos indicados y navega al formulario de checkout."""
    inventory_page = InventoryPage(driver)
    for nombre in nombres_productos:
        inventory_page.agregar_producto(nombre)
    inventory_page.ir_al_carrito()
    CartPage(driver).avanzar_a_checkout()
    return CheckoutPage(driver)


@pytest.mark.ui
def test_complete_checkout_flow(logged_in_driver):
    """Flujo E2E: inventario -> carrito -> datos envío -> cálculo total -> confirmación."""
    productos_seleccionados = [PRODUCTS[0]["nombre"], PRODUCTS[1]["nombre"]]
    subtotal_esperado = round(PRODUCTS[0]["precio"] + PRODUCTS[1]["precio"], 2)

    checkout_page = _iniciar_checkout_con_productos(
        logged_in_driver, productos_seleccionados
    )
    datos_validos = CHECKOUT_DATA["valid"]
    checkout_page.completar_informacion(
        datos_validos["first_name"],
        datos_validos["last_name"],
        datos_validos["postal_code"],
    )

    resumen_productos = checkout_page.obtener_productos_resumen()
    for nombre in productos_seleccionados:
        assert nombre in resumen_productos

    subtotal = checkout_page.obtener_subtotal()
    impuestos = checkout_page.obtener_impuestos()
    total = checkout_page.obtener_total()

    assert subtotal == pytest.approx(subtotal_esperado)
    assert total == pytest.approx(subtotal + impuestos)

    checkout_page.finalizar_compra()
    assert "/checkout-complete.html" in logged_in_driver.current_url
    assert checkout_page.obtener_mensaje_confirmacion() == "Thank you for your order!"


@pytest.mark.ui
@pytest.mark.negative
@pytest.mark.parametrize(
    "case",
    CHECKOUT_DATA["invalid"],
    ids=[c["message"] for c in CHECKOUT_DATA["invalid"]],
)
def test_checkout_with_missing_data(logged_in_driver, case):
    """Escenarios negativos de checkout cuando falta algún campo obligatorio."""
    checkout_page = _iniciar_checkout_con_productos(
        logged_in_driver, [PRODUCTS[0]["nombre"]]
    )
    checkout_page.completar_informacion(
        case["first_name"], case["last_name"], case["postal_code"]
    )
    assert case["message"] in checkout_page.obtener_mensaje_error()
