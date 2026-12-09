"""Page Object del flujo de Checkout (información, resumen y confirmación)."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    """Encapsula los pasos de Checkout Step 1, Step 2 y Complete."""

    _TITLE = (By.CSS_SELECTOR, "[data-test='title']")
    _FIRST_NAME = (By.ID, "first-name")
    _LAST_NAME = (By.ID, "last-name")
    _POSTAL_CODE = (By.ID, "postal-code")
    _CONTINUE_BUTTON = (By.ID, "continue")
    _ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    _CART_ITEMS = (By.CLASS_NAME, "cart_item")
    _ITEM_NAMES = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    _SUBTOTAL = (By.CLASS_NAME, "summary_subtotal_label")
    _TAX = (By.CLASS_NAME, "summary_tax_label")
    _TOTAL = (By.CLASS_NAME, "summary_total_label")
    _FINISH_BUTTON = (By.ID, "finish")

    _COMPLETE_HEADER = (By.CSS_SELECTOR, "[data-test='complete-header']")

    def completar_informacion(
        self, nombre: str, apellido: str, codigo_postal: str
    ) -> None:
        """Completa los datos de envío y continúa al resumen de la compra."""
        self.log.info("Completando datos de checkout")
        self.type(self._FIRST_NAME, nombre)
        self.type(self._LAST_NAME, apellido)
        self.type(self._POSTAL_CODE, codigo_postal)
        self.click(self._CONTINUE_BUTTON)

    def obtener_mensaje_error(self) -> str:
        return self.get_text(self._ERROR_MESSAGE)

    def obtener_productos_resumen(self) -> list[str]:
        return [el.text for el in self.find_all(self._ITEM_NAMES)]

    def _parse_amount(self, locator: tuple[str, str]) -> float:
        """Extrae el valor numérico de etiquetas con formato '<Etiqueta>: $<monto>'."""
        raw_text = self.get_text(locator)
        return float(raw_text.split("$")[1])

    def obtener_subtotal(self) -> float:
        return self._parse_amount(self._SUBTOTAL)

    def obtener_impuestos(self) -> float:
        return self._parse_amount(self._TAX)

    def obtener_total(self) -> float:
        return self._parse_amount(self._TOTAL)

    def finalizar_compra(self) -> None:
        self.log.info("Finalizando la orden de compra")
        self.click(self._FINISH_BUTTON)

    def obtener_mensaje_confirmacion(self) -> str:
        return self.get_text(self._COMPLETE_HEADER)
