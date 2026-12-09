"""Page Object de la pantalla de catálogo / inventario de SauceDemo."""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


class InventoryPage(BasePage):
    """Encapsula las acciones sobre el listado de productos, filtros y menú."""

    _TITLE = (By.CSS_SELECTOR, "[data-test='title']")
    _PRODUCTS = (By.CLASS_NAME, "inventory_item")
    _ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    _ITEM_PRICES = (By.CLASS_NAME, "inventory_item_price")
    _SORT_SELECT = (By.CSS_SELECTOR, "[data-test='product-sort-container']")
    _CART_LINK = (By.CSS_SELECTOR, "[data-test='shopping-cart-link']")
    _CART_BADGE = (By.CSS_SELECTOR, "[data-test='shopping-cart-badge']")
    _MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    _LOGOUT_LINK = (By.ID, "logout_sidebar_link")

    def _add_button_locator(self, product_name: str) -> tuple[str, str]:
        slug = self.normalize_slug(product_name)
        return (By.CSS_SELECTOR, f"[data-test='add-to-cart-{slug}']")

    def _remove_button_locator(self, product_name: str) -> tuple[str, str]:
        slug = self.normalize_slug(product_name)
        return (By.CSS_SELECTOR, f"[data-test='remove-{slug}']")

    def obtener_titulo(self) -> str:
        return self.get_text(self._TITLE)

    def esta_cargada(self) -> bool:
        """Verifica que la página de inventario se haya cargado correctamente."""
        return self.obtener_titulo() == "Products"

    def obtener_cantidad_productos(self) -> int:
        return len(self.find_all(self._PRODUCTS))

    def obtener_nombres_productos(self) -> list[str]:
        return [el.text for el in self.find_all(self._ITEM_NAMES)]

    def obtener_precios_productos(self) -> list[float]:
        return [
            float(el.text.replace("$", ""))
            for el in self.find_all(self._ITEM_PRICES)
        ]

    def menu_visible(self) -> bool:
        return self.is_visible(self._MENU_BUTTON)

    def filtro_visible(self) -> bool:
        return self.is_visible(self._SORT_SELECT)

    def ordenar_por(self, criterio_visible: str) -> None:
        """Selecciona una opción del menú desplegable de ordenamiento."""
        self.log.info("Ordenando productos por '%s'", criterio_visible)
        Select(self.find(self._SORT_SELECT)).select_by_visible_text(criterio_visible)

    def agregar_producto(self, nombre_producto: str) -> None:
        """Agrega un producto al carrito según su nombre o slug."""
        self.log.info("Agregando producto '%s' al carrito", nombre_producto)
        self.click(self._add_button_locator(nombre_producto))

    def quitar_producto(self, nombre_producto: str) -> None:
        """Quita un producto del carrito desde la vista de inventario."""
        self.log.info("Quitando producto '%s' desde inventario", nombre_producto)
        self.click(self._remove_button_locator(nombre_producto))

    def obtener_contador_carrito(self) -> int:
        """Devuelve la cantidad mostrada en el badge del carrito (0 si está vacío)."""
        badges = self.driver.find_elements(*self._CART_BADGE)
        return int(badges[0].text) if badges else 0

    def ir_al_carrito(self) -> None:
        self.log.info("Navegando al carrito de compras")
        self.click(self._CART_LINK)

    def cerrar_sesion(self) -> None:
        """Abre el menú lateral y cierra la sesión actual."""
        self.log.info("Cerrando sesión desde el menú lateral")
        self.click(self._MENU_BUTTON)
        self.click(self._LOGOUT_LINK)
