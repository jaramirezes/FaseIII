# 1. Importaciones para validar manifiesto GitOps, registro de modelos y simular despliegue en staging
from datetime import datetime, timezone
import json
from pathlib import Path
from typing import Optional
import yaml


def f_ejecutar_despliegue_simulado(
    p_ruta_manifest: Path,
    p_ruta_registry: Path,
    p_ruta_tabulador: Optional[Path] = None
) -> dict:
    """2. Valida manifiesto GitOps, registro de modelos y tabulador de costos, y genera estado de despliegue."""
    with p_ruta_manifest.open("r", encoding="utf-8") as v_f_manifest:
        v_manifest = yaml.safe_load(v_f_manifest)

    with p_ruta_registry.open("r", encoding="utf-8") as v_f_registry:
        v_registry = json.load(v_f_registry)

    v_spec = v_manifest["spec"]
    v_ruta_tabulador_efectiva = (
        p_ruta_tabulador
        if p_ruta_tabulador is not None
        else Path(v_spec["pricing_catalog"]["path"])
    )

    assert (
        v_ruta_tabulador_efectiva.exists() and v_ruta_tabulador_efectiva.is_file()
    ), f"No existe {v_ruta_tabulador_efectiva}"

    v_modelo_manifest = v_spec["model"]["name"]
    v_version_manifest = v_spec["model"]["version"]

    assert v_modelo_manifest == v_registry["model_name"], "El nombre del modelo no coincide con el registro"
    assert v_version_manifest == v_registry["active_version"], "La version del modelo no coincide con la activa"

    v_estado_despliegue = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "environment": v_manifest["metadata"]["environment"],
        "status": "DEPLOYED",
        "model_name": v_modelo_manifest,
        "model_version": v_version_manifest,
        "tabulador_archivo": str(v_ruta_tabulador_efectiva),
        "service_image": v_spec["runtime"]["container_image"],
        "replicas": v_spec["runtime"]["replicas"],
        "max_latency_ms": v_spec["observability"]["max_latency_ms"],
        "confidence_threshold": v_spec["observability"]["min_confidence_threshold"]
    }
    return v_estado_despliegue


if __name__ == "__main__":
    v_resultado = f_ejecutar_despliegue_simulado(
        Path("config/deploy_manifest.yaml"),
        Path("artifacts/model_registry.json")
    )
    print(json.dumps(v_resultado, indent=2))
