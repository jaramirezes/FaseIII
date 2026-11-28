# 1. Importaciones para validar manifiesto GitOps y estructura de datos
from pathlib import Path
import pandas as pd
import pytest
import yaml


def f_cargar_manifiesto(p_ruta_manifiesto: Path) -> dict:
    """2. Carga el archivo YAML del manifiesto GitOps."""
    with p_ruta_manifiesto.open("r", encoding="utf-8") as v_archivo:
        v_contenido = yaml.safe_load(v_archivo)
    return v_contenido


def test_manifiesto_gitops_estructura():
    """3. Verifica existencia y campos clave del manifiesto de despliegue."""
    v_ruta = Path("config/deploy_manifest.yaml")
    assert v_ruta.exists(), "No se encontro config/deploy_manifest.yaml"

    v_manifiesto = f_cargar_manifiesto(v_ruta)
    v_spec = v_manifiesto.get("spec", {})

    assert v_spec.get("model", {}).get("name") == "modelo_vit_siniestros"
    assert v_spec.get("pricing_catalog", {}).get("path")
    assert v_spec.get("observability", {}).get("max_latency_ms", 0) > 0


def test_tabulador_costos_si_existe():
    """4. Valida estructura del tabulador si esta presente en el entorno."""
    v_manifiesto = f_cargar_manifiesto(Path("config/deploy_manifest.yaml"))
    v_ruta_tabulador = Path(v_manifiesto["spec"]["pricing_catalog"]["path"])

    if not v_ruta_tabulador.exists():
        pytest.skip("Tabulador no copiado en FaseIII para evitar duplicacion; verificar ruta")

    v_df = pd.read_csv(v_ruta_tabulador)
    assert not v_df.empty, "El tabulador de costos esta vacio"
    assert len(v_df.columns) >= 2, "Se esperan al menos dos columnas en el tabulador"
