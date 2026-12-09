"""Clase base con esperas explícitas y helpers comunes para Page Objects."""

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from utils.config import DEFAULT_TIMEOUT
from utils.logger import get_logger


class BasePage:
    """Provee métodos reutilizables con esperas explícitas para todas las páginas."""

    def __init__(self, driver) -> None:
        self.driver = driver
        self.wait = WebDriverWait(driver, DEFAULT_TIMEOUT)
        self.log = get_logger(self.__class__.__name__)

    def find(self, locator: tuple[str, str]) -> WebElement:
        """Espera a que un elemento sea visible y lo devuelve."""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_all(self, locator: tuple[str, str]) -> list[WebElement]:
        """Espera a que los elementos estén presentes en el DOM y los devuelve."""
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    def click(self, locator: tuple[str, str]) -> None:
        """Espera a que el elemento sea clickeable y hace clic."""
        self.log.info("Clic en elemento %s", locator)
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type(self, locator: tuple[str, str], text: str) -> None:
        """Limpia un campo visible y escribe el texto indicado."""
        self.log.info("Escribiendo texto en elemento %s", locator)
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator: tuple[str, str]) -> str:
        """Obtiene el texto visible de un elemento."""
        return self.find(locator).text

    def is_visible(self, locator: tuple[str, str], timeout: int = 3) -> bool:
        """Verifica si un elemento es visible dentro del tiempo indicado."""
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    @staticmethod
    def normalize_slug(product_name: str) -> str:
        """Convierte el nombre visible de un producto al slug usado en data-test."""
        return product_name.strip().lower().replace(" ", "-")
