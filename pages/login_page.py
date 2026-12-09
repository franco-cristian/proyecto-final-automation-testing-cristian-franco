"""Page Object de la pantalla de inicio de sesión de SauceDemo."""

from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from utils.config import BASE_URL


class LoginPage(BasePage):
    """Encapsula los localizadores y acciones de la página de Login."""

    _USERNAME_INPUT = (By.ID, "user-name")
    _PASSWORD_INPUT = (By.ID, "password")
    _LOGIN_BUTTON = (By.ID, "login-button")
    _ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")
    _APP_LOGO = (By.CLASS_NAME, "app_logo")

    def abrir(self) -> "LoginPage":
        """Navega hacia la URL base de la aplicación."""
        self.log.info("Abriendo página de login: %s", BASE_URL)
        self.driver.get(BASE_URL)
        return self

    def ingresar_usuario(self, usuario: str) -> None:
        self.type(self._USERNAME_INPUT, usuario)

    def ingresar_password(self, password: str) -> None:
        self.type(self._PASSWORD_INPUT, password)

    def hacer_click_login(self) -> None:
        self.click(self._LOGIN_BUTTON)

    def login(self, usuario: str, password: str) -> None:
        """Ejecuta el flujo completo de inicio de sesión."""
        self.log.info("Intentando iniciar sesión con usuario '%s'", usuario or "<vacío>")
        self.ingresar_usuario(usuario)
        self.ingresar_password(password)
        self.hacer_click_login()

    def obtener_mensaje_error(self) -> str:
        """Devuelve el mensaje de error mostrado tras un intento fallido."""
        return self.get_text(self._ERROR_MESSAGE)

    def es_boton_login_visible(self) -> bool:
        """Comprueba si el botón de login está visible en pantalla."""
        return self.is_visible(self._LOGIN_BUTTON)
