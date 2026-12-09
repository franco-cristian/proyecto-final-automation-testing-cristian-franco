"""Page Object de la pantalla del carrito de compras de SauceDemo."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CartPage(BasePage):
    """Encapsula las acciones y validaciones dentro de la vista del carrito."""

    _TITLE = (By.CSS_SELECTOR, "[data-test='title']")
    _CART_ITEMS = (By.CLASS_NAME, "cart_item")
    _ITEM_NAMES = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    _ITEM_PRICES = (By.CSS_SELECTOR, "[data-test='inventory-item-price']")
    _CONTINUE_SHOPPING_BUTTON = (By.ID, "continue-shopping")
    _CHECKOUT_BUTTON = (By.ID, "checkout")

    def obtener_titulo(self) -> str:
        return self.get_text(self._TITLE)

    def obtener_cantidad_productos(self) -> int:
        return len(self.driver.find_elements(*self._CART_ITEMS))

    def obtener_nombres_productos(self) -> list[str]:
        return [el.text for el in self.driver.find_elements(*self._ITEM_NAMES)]

    def obtener_precios_productos(self) -> list[float]:
        return [
            float(el.text.replace("$", ""))
            for el in self.driver.find_elements(*self._ITEM_PRICES)
        ]

    def eliminar_producto(self, nombre_producto: str) -> None:
        """Elimina un producto del carrito usando su nombre o slug."""
        slug = self.normalize_slug(nombre_producto)
        self.log.info("Eliminando '%s' del carrito", nombre_producto)
        self.click((By.CSS_SELECTOR, f"[data-test='remove-{slug}']"))

    def continuar_comprando(self) -> None:
        self.click(self._CONTINUE_SHOPPING_BUTTON)

    def avanzar_a_checkout(self) -> None:
        self.log.info("Avanzando al formulario de checkout")
        self.click(self._CHECKOUT_BUTTON)
