# Framework de Automatización de Pruebas – Proyecto Final Integrador

Framework de QA Automation desarrollado en Python que integra pruebas de interfaz (UI) con Selenium y pruebas de API con Requests. Utiliza Pytest, Page Object Model (POM), capturas ante fallos y reportes HTML.

## 1. Tecnologías

- Python 3.10 o superior
- Selenium 4
- Requests
- Pytest
- pytest-html
- Chrome / ChromeDriver (Selenium Manager puede resolver el driver automáticamente)

## 2. Sitios bajo prueba

- **UI:** https://www.saucedemo.com/
- **API:** https://jsonplaceholder.typicode.com/

Las APIs de JSONPlaceholder simulan operaciones de escritura: POST y DELETE devuelven respuestas de ejemplo y no modifican datos persistentes.

## 3. Estructura

```text
framework_qa_automation/
├── pages/
│   ├── base_page.py
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/
│   ├── ui/
│   │   ├── test_login.py
│   │   ├── test_inventory_cart.py
│   │   └── test_checkout.py
│   └── api/
│       └── test_posts_api.py
├── screenshots/
├── reports/
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```

## 4. Instalación en Windows (PowerShell)

Clonar el repositorio o descomprimir el proyecto. Abrir la carpeta en VS Code y ejecutar:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Si PowerShell bloquea la activación del entorno:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## 5. Ejecución

Todas las pruebas:

```powershell
pytest
```

Solo UI:

```powershell
pytest -m ui
```

Solo API:

```powershell
pytest -m api
```

UI en modo headless:

```powershell
pytest -m ui --headless
```

Generar reporte HTML:

```powershell
pytest --html=reports/reporte.html --self-contained-html
```

Ejecutar pruebas y generar reporte:

```powershell
pytest --html=reports/reporte.html --self-contained-html
```

Abrir el reporte en Windows:

```powershell
start reports\reporte.html
```

## 6. Casos de prueba implementados

### UI – Selenium

| ID | Caso | Tipo |
|---|---|---|
| UI-01 | Login con credenciales válidas | Happy path |
| UI-02 | Login con credenciales inválidas | Negativo |
| UI-03 | Visualizar los seis productos del catálogo | Happy path |
| UI-04 | Agregar producto y actualizar contador | Happy path |
| UI-05 | Verificar producto dentro del carrito | Happy path |
| UI-06 | Completar compra correctamente | Happy path |
| UI-07 | Continuar checkout sin nombre | Negativo |

### API – Requests

| ID | Método | Endpoint | Validación principal |
|---|---|---|---|
| API-01 | GET | `/posts/1` | HTTP 200 y estructura del JSON |
| API-02 | POST | `/posts` | HTTP 201 y datos enviados |
| API-03 | DELETE | `/posts/1` | HTTP 200 |

## 7. Buenas prácticas aplicadas

- **Page Object Model:** los localizadores y acciones de cada pantalla están separados de los tests.
- **Fixtures de Pytest:** inicialización y cierre del navegador y sesión HTTP.
- **Aserciones:** cada prueba verifica resultados esperados.
- **Separación UI/API:** suites independientes y marcadores para ejecutarlas por separado.
- **Evidencia:** si una prueba UI falla durante su ejecución, se guarda una captura PNG en `screenshots/`.
- **Reporte:** pytest-html genera un informe visual con resultados, errores y trazas.

## 8. Evidencias para la entrega

Incluir en la presentación o repositorio:

1. Estructura del proyecto en VS Code.
2. Ejecución de las pruebas UI.
3. Ejecución de las pruebas API.
4. Reporte HTML generado.
5. Una captura de pantalla de ejemplo ante un fallo (si se produce).
6. Repositorio GitHub con README e instrucciones.

## 9. Consideraciones

- Se necesita conexión a Internet para acceder a los sitios demo.
- Chrome debe estar instalado.
- Selenium Manager intenta gestionar automáticamente el controlador del navegador.
- Las pruebas dependen de que los sitios demo mantengan sus selectores y comportamiento.
- Si una prueba falla por un cambio externo del sitio, revisar el localizador y no eliminar la aserción sin investigar.

## 10. Mejoras futuras

- Configuración por variables de entorno.
- Logging estructurado.
- Allure Reports.
- Integración continua con GitHub Actions.
- Datos de prueba separados del código.
- Validaciones de esquema JSON y pruebas parametrizadas.
