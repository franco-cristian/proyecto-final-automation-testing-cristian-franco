"""Fixtures globales de Pytest y hook de capturas de pantalla ante fallos."""

import base64
from datetime import datetime

import pytest
from pytest_html import extras
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from pages.login_page import LoginPage
from utils.config import HEADLESS, PASSWORD, SCREENSHOTS_DIR, STANDARD_USER
from utils.logger import get_logger

log = get_logger("conftest")


@pytest.fixture
def driver():
    """Inicializa una instancia independiente de Chrome por cada prueba de UI."""
    options = Options()
    if HEADLESS:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-features=PasswordLeakDetection")
    options.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
        },
    )
    options.add_experimental_option("excludeSwitches", ["enable-automation"])

    log.info("Iniciando navegador Chrome (headless=%s)", HEADLESS)
    browser = webdriver.Chrome(options=options)
    if not HEADLESS:
        browser.maximize_window()

    yield browser

    log.info("Cerrando navegador Chrome")
    browser.quit()


@pytest.fixture
def logged_in_driver(driver):
    """Devuelve un navegador con sesión iniciada como usuario estándar."""
    LoginPage(driver).abrir().login(STANDARD_USER, PASSWORD)
    return driver


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Registra el resultado de cada prueba y captura pantalla si falla un test de UI."""
    outcome = yield
    report = outcome.get_result()
    report.extras = getattr(report, "extras", [])

    if report.when == "call":
        log.info(
            "Resultado %s -> %s (%.2fs)",
            item.name,
            report.outcome.upper(),
            report.duration,
        )

    if report.when in ("setup", "call") and report.failed:
        browser = item.funcargs.get("driver") or item.funcargs.get("logged_in_driver")
        if browser is None:
            return

        SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        safe_name = "".join(
            ch if ch.isalnum() or ch in "-_" else "_" for ch in item.name
        )
        screenshot_path = SCREENSHOTS_DIR / f"{timestamp}_{safe_name}.png"
        browser.save_screenshot(str(screenshot_path))
        log.error("Fallo detectado en %s. Captura guardada en %s", item.name, screenshot_path)

        encoded_image = base64.b64encode(screenshot_path.read_bytes()).decode("utf-8")
        report.extras.append(extras.png(encoded_image, name=screenshot_path.name))
