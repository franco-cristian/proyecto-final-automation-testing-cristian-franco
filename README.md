# Proyecto Final – Framework de Automatización de Pruebas QA

Framework de testing automatizado en Python desarrollado como Trabajo Final Integrador. Combina pruebas end-to-end (E2E) de **interfaz web (UI)** sobre [SauceDemo](https://www.saucedemo.com/) con **Selenium WebDriver** y pruebas de **API REST** sobre [JSONPlaceholder](https://jsonplaceholder.typicode.com/) con **Requests**, aplicando el patrón **Page Object Model (POM)**, parametrización con datos externos, reportes HTML con capturas automáticas ante fallos, logging detallado e integración continua con **GitHub Actions**.

**Estudiante:** Cristian Ricardo Franco  
**Repositorio:** [proyecto-final-automation-testing-cristian-franco](https://github.com/franco-cristian/proyecto-final-automation-testing-cristian-franco)

---

## 1. Propósito del Proyecto

Garantizar la calidad funcional mediante una suite independiente, escalable y mantenible capaz de:
- Validar flujos críticos completos de usuario en una aplicación web (autenticación positiva y negativa, catálogo, ordenamiento, gestión del carrito, checkout E2E con validación de cálculos e impuestos, y cierre de sesión).
- Validar endpoints HTTP (`GET`, `POST`, `PUT`, `DELETE`), escenarios de error (`404`), esquemas JSON, tiempos de respuesta y encadenamiento de peticiones en una API pública.
- Generar evidencia clara y trazable en cada ejecución mediante reportes HTML autocontenidos, capturas de pantalla ante errores y archivos de log.

---

## 2. Tecnologías Utilizadas

| Tecnología | Versión / Rol | Uso en el proyecto |
| :--- | :--- | :--- |
| **Python** | 3.12 | Lenguaje de programación principal |
| **Pytest** | 9.1.1 | Framework de ejecución, fixtures, parametrización y marcadores |
| **Selenium WebDriver** | 4.51.0 | Automatización de navegador Chrome para pruebas de UI |
| **Requests** | 2.34.2 | Cliente HTTP para pruebas de endpoints REST |
| **Pytest-HTML** | 4.2.0 | Generación de reportes HTML detallados (`--self-contained-html`) |
| **Page Object Model** | Patrón de diseño | Separación entre lógica de páginas y aserciones de prueba |
| **CSV / JSON** | Datos externos | Parametrización data-driven de casos positivos y negativos |
| **Logging** | Biblioteca estándar | Registro cronológico en consola y archivos `.log` |
| **Git & GitHub** | Control de versiones | Desarrollo incremental por ramas (`feature/*`) y merges a `main` |
| **GitHub Actions** | CI/CD | Ejecución automática en cada `push`/`pull_request` y guardado de artefactos |

---

## 3. Estructura del Proyecto

```text
proyecto-final-automation-testing-cristian-franco/
├── .github/
│   └── workflows/
│       └── tests.yml           # Pipeline de CI/CD en GitHub Actions
├── data/
│   ├── login_data.csv          # Casos positivos y negativos de login
│   ├── products.json           # Catálogo de productos y precios esperados
│   └── checkout_data.json      # Datos válidos e inválidos para el checkout
├── pages/
│   ├── base_page.py            # Esperas explícitas y helpers reutilizables
│   ├── login_page.py           # Login, mensajes de error y verificación de sesión
│   ├── inventory_page.py       # Catálogo, filtros de ordenamiento, carrito y logout
│   ├── cart_page.py            # Verificación de ítems, precios y eliminación
│   └── checkout_page.py        # Formulario, resumen matemático y confirmación
├── tests/
│   ├── ui/
│   │   ├── test_login.py       # Login data-driven (CSV) y logout
│   │   ├── test_inventory.py   # Catálogo, componentes UI, ordenamiento y stock en carrito
│   │   ├── test_cart.py        # Validación de productos/precios (JSON) y eliminación
│   │   └── test_checkout.py    # Flujo E2E completo y validaciones negativas de campos
│   └── api/
│       └── test_api.py         # GET, GET 404, POST, PUT, DELETE y encadenamiento
├── utils/
│   ├── config.py               # URLs, timeouts, rutas absolutas y modo headless
│   ├── data_reader.py          # Lectores de archivos CSV y JSON
│   └── logger.py               # Configuración de logging por ejecución
├── logs/                       # Archivos de log generados (excluidos en Git)
├── reports/
│   └── screenshots/            # Capturas de pantalla en fallos (excluidas en Git)
├── conftest.py                 # Fixtures de driver y hook de screenshots en Base64
├── pytest.ini                  # Configuración global, marcadores y reporte HTML
├── requirements.txt            # Dependencias exactas del proyecto
├── .gitignore                  # Exclusiones de entornos, cache y artefactos
└── README.md                   # Documentación del proyecto
```

---

## 4. Instalación de Dependencias

Requiere **Google Chrome** instalado (Selenium Manager gestiona automáticamente el driver compatible).

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/franco-cristian/proyecto-final-automation-testing-cristian-franco.git
   cd proyecto-final-automation-testing-cristian-franco
   ```

2. **Crear y activar el entorno virtual:**

   **Opción A — Conda (entorno recomendado utilizado en desarrollo):**
   ```powershell
   conda create -n test_env python=3.12 -y
   conda activate test_env
   ```

   **Opción B — `venv` estándar (Windows PowerShell):**
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   **Opción B — `venv` estándar (Linux / macOS):**
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

3. **Instalar las dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

---

## 5. Ejecución de las Pruebas

La configuración en `pytest.ini` habilita la salida detallada (`-v`), el logging en consola y la generación automática del reporte HTML.

| Objetivo | Comando |
| :--- | :--- |
| **Ejecutar toda la suite (UI + API)** | `pytest` |
| **Solo pruebas de interfaz (UI)** | `pytest -m ui` |
| **Solo pruebas de API** | `pytest -m api` |
| **Solo escenarios negativos** | `pytest -m negative` |

**Ejecutar en modo headless (sin ventana de navegador):**

- **Windows PowerShell:**
  ```powershell
  $env:HEADLESS="true"; pytest
  ```
- **Linux / macOS / Git Bash:**
  ```bash
  HEADLESS=true pytest
  ```

---

## 6. Interpretación de los Reportes y Evidencias

Cada ejecución genera tres salidas complementarias para facilitar el diagnóstico:

1. **Reporte HTML (`reports/reporte.html`):**
   - Muestra el resumen general con cantidad de pruebas **Passed**, **Failed**, **Skipped**, duración individual y duración total de la suite.
   - Al desplegar cualquier caso ejecutado se visualizan los pasos registrados en `log` y, si un test de UI falla, la **captura de pantalla embebida directamente en el reporte** (formato `--self-contained-html`, portable sin depender de rutas locales).
2. **Capturas de pantalla ante fallos (`reports/screenshots/`):**
   - Cuando una prueba de interfaz falla, el hook `pytest_runtest_makereport` guarda automáticamente una imagen con nombre descriptivo que incluye fecha/hora y nombre del test:
     `YYYYMMDD_HHMMSS_<nombre_del_test>.png`.
3. **Logs detallados (`logs/ejecucion_<fecha_hora>.log`):**
   - Registran con marca temporal (`INFO` / `ERROR`) la apertura de navegador, URLs visitadas, acciones sobre elementos, peticiones y códigos de estado HTTP, tiempos de respuesta y resultado de cada test para depuración rápida.

---

## Casos de Prueba Cubiertos

- **UI (19 ejecuciones parametrizadas e independientes):**
  - Login exitoso (`standard_user`, `performance_glitch_user`) y escenarios negativos desde CSV (`locked_out_user`, credenciales incorrectas, usuario vacío, contraseña vacía).
  - Cierre de sesión desde menú lateral (`test_logout`).
  - Carga del catálogo, visibilidad de menú y filtro, ordenamiento por precio ascendente/descendente, y alta/baja de producto en inventario.
  - Verificación de nombre y precio en carrito leyendo `data/products.json`, y eliminación desde el carrito.
  - Flujo E2E completo hasta `checkout-complete.html` verificando productos, subtotal, impuestos y total (`subtotal + impuestos == total`), más validación de errores por campos obligatorios faltantes desde `data/checkout_data.json`.
- **API (6 pruebas REST sobre JSONPlaceholder):**
  - `GET /posts/1` (`200 OK`, headers, esquema, contenido y tiempo de respuesta).
  - `GET /posts/99999` (`404 Not Found` como escenario negativo).
  - `POST /posts` (`201 Created` y consistencia del recurso creado).
  - `PUT /posts/1` (`200 OK` y validación de actualización).
  - `DELETE /posts/1` (`200 OK` y cuerpo vacío).
  - Encadenamiento de peticiones: consulta `GET /users/1` para obtener `id` y luego valida `GET /posts?userId={id}`.

---

## Integración Continua (GitHub Actions)

El flujo definido en `.github/workflows/tests.yml` se dispara automáticamente en cada `push` o `pull_request` hacia `main`. Ejecuta toda la suite en Ubuntu con Chrome en modo `HEADLESS=true` y publica `reports/` y `logs/` como artefacto descargable (`reportes-qa`) en la pestaña **Actions** incluso si alguna prueba falla.
