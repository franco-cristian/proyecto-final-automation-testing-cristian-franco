"""Pruebas automatizadas del carrito de compras en SauceDemo."""

import pytest

from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
from utils.data_reader import read_json

PRODUCTS = read_json("products.json")


@pytest.mark.ui
@pytest.mark.parametrize(
    "producto",
    PRODUCTS,
    ids=[p["nombre"] for p in PRODUCTS],
)
def test_add_product_to_cart_from_json(logged_in_driver, producto):
    """Agrega cada producto del JSON al carrito y valida nombre y precio."""
    inventory_page = InventoryPage(logged_in_driver)
    inventory_page.agregar_producto(producto["nombre"])
    assert inventory_page.obtener_contador_carrito() == 1

    inventory_page.ir_al_carrito()
    assert "/cart.html" in logged_in_driver.current_url

    cart_page = CartPage(logged_in_driver)
    assert cart_page.obtener_titulo() == "Your Cart"
    assert cart_page.obtener_cantidad_productos() == 1
    assert producto["nombre"] in cart_page.obtener_nombres_productos()
    assert producto["precio"] in cart_page.obtener_precios_productos()


@pytest.mark.ui
def test_remove_product_from_cart(logged_in_driver):
    """Agrega un producto, lo elimina dentro del carrito y verifica que quede vacío."""
    inventory_page = InventoryPage(logged_in_driver)
    producto = PRODUCTS[0]["nombre"]

    inventory_page.agregar_producto(producto)
    inventory_page.ir_al_carrito()

    cart_page = CartPage(logged_in_driver)
    assert cart_page.obtener_cantidad_productos() == 1

    cart_page.eliminar_producto(producto)
    assert cart_page.obtener_cantidad_productos() == 0
