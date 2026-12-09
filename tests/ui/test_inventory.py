"""Pruebas automatizadas del catálogo e inventario de SauceDemo."""

import pytest

from pages.inventory_page import InventoryPage
from utils.data_reader import read_json

PRODUCTS = read_json("products.json")


@pytest.mark.ui
def test_inventory_catalog_and_components(logged_in_driver):
    """Verifica que el catálogo cargue productos y componentes clave de UI."""
    inventory_page = InventoryPage(logged_in_driver)

    assert inventory_page.esta_cargada()
    assert inventory_page.obtener_cantidad_productos() > 0
    assert inventory_page.menu_visible()
    assert inventory_page.filtro_visible()


@pytest.mark.ui
@pytest.mark.parametrize(
    "sort_label,expected_desc",
    [
        ("Price (low to high)", False),
        ("Price (high to low)", True),
    ],
    ids=["precio_ascendente", "precio_descendente"],
)
def test_inventory_sort_by_price(logged_in_driver, sort_label, expected_desc):
    """Verifica el ordenamiento de productos por precio ascendente y descendente."""
    inventory_page = InventoryPage(logged_in_driver)
    inventory_page.ordenar_por(sort_label)

    precios = inventory_page.obtener_precios_productos()
    assert precios == sorted(precios, reverse=expected_desc)


@pytest.mark.ui
def test_add_and_remove_product_from_inventory(logged_in_driver):
    """Verifica agregar y quitar un producto directamente desde el inventario."""
    inventory_page = InventoryPage(logged_in_driver)
    producto = PRODUCTS[0]["nombre"]

    assert inventory_page.obtener_contador_carrito() == 0
    inventory_page.agregar_producto(producto)
    assert inventory_page.obtener_contador_carrito() == 1

    inventory_page.quitar_producto(producto)
    assert inventory_page.obtener_contador_carrito() == 0
