# 1. Importaciones para probar el modulo FastAPI existente si esta disponible
from pathlib import Path
from fastapi.testclient import TestClient
import pytest


def f_cargar_app():
    """2. Intenta importar app desde fuentes/main.py si existe en la ruta."""
    v_ruta_main = Path("fuentes/main.py")
    if not v_ruta_main.exists():
        pytest.skip("fuentes/main.py no esta en FaseIII; se reutiliza desde repositorios previos")

    from fuentes.main import app  # noqa: E402
    return app


def test_respuesta_api_basica():
    """3. Comprueba que la API responda sin error interno de servidor."""
    v_app = f_cargar_app()
    v_cliente = TestClient(v_app)

    for v_endpoint in ("/health", "/docs", "/"):
        v_resp = v_cliente.get(v_endpoint)
        if v_resp.status_code != 404:
            assert v_resp.status_code < 500, f"Falla en {v_endpoint}: {v_resp.status_code}"
            return

    pytest.skip("Sin rutas GET /, /health o /docs disponibles para prueba rapida")
