# 🛡️ Portafolio Técnico-Estratégico y Operación MLOps: Valuación de Siniestros Vehiculares (ViT)

Este repositorio (`jaramirezes/FaseIII`) integra la solución de visión por computadora con **Vision Transformer (ViT)** para identificar daños vehiculares y calcular importes de reparación a partir de un catálogo de costos, integrando el impacto de negocio con una arquitectura operativa, pruebas automatizadas, observabilidad y retorno seguro.

## 📌 Visión General y Valor de Negocio

* **Descripción del proyecto:** Identifica el tipo de daño en un vehículo siniestrado mediante IA y cruza el resultado con las características del auto (**marca, modelo, año y tipo de vehículo**) en un tabulador de costos (`datos/tabulador_costos_siniestros.csv`, 390 filas y 7 columnas) para estimar el importe de reparación.
* **Problema abordado:** Las valuaciones manuales basadas únicamente en la experiencia del valuador pueden generar diferencias frente al importe real, fricciones o desacuerdos con el cliente y tiempos de respuesta elevados.
* **Valor de negocio generado:** Mejora la experiencia del cliente con estimaciones más consistentes y transparentes, reduce los tiempos de respuesta y aporta gobernanza mediante configuraciones declarativas, pruebas y control de incidentes.

## 📁 Estructura del Repositorio

El proyecto organiza su arquitectura en módulos de código, configuración, artefatos, pruebas, telemetría y documentación ejecutiva:

```text
FaseIII
├── artifacts/                                  # Artefactos generados y registro de modelos
│   └── model_registry.json                     # Registro de versión activa del modelo y metadatos
├── config/                                     # Archivos de configuración y manifiestos de despliegue
│   └── deploy_manifest.yaml                    # Manifiesto declarativo de despliegue, réplicas y umbrales
├── fuentes/                            	      # Código fuente y scripts de observabilidad
│   ├── Actividad8.ipynb                	      # Notebook integral de desarrollo y pruebas
│   ├── monitoring.py                   	      # Motor de monitoreo, métricas y validación de SLOs
│   ├── runbooks.py                     	      # Playbooks automatizados de respuesta a incidentes
│   ├── simulate_incidents.py           	      # Simulador de degradación (Data Drift, latencia, fallos)
│   ├── frontend.py                     	      # Interfaz gráfica y de usuario para interacción
│   ├── main.py                         	      # Script principal de la API y puntos de entrada (Endpoints)
│   ├── modelo_siniestros.py            	      # Lógica de procesamiento y arquitectura de inferencia
│   ├── validar_y_desplegar_gitops.ipynb        # validar manifiesto, registro y tabulador desde github
│   └── simular.py                      	      # Script de pruebas funcionales y simulación de peticiones
├── datos/                                     	# Carpeta de insumos y catálogos base
│   ├── imagenes_entrenamiento.zip            	# Dataset comprimido para entrenamiento
│   └── tabulador_costos_siniestros.csv       	# Tabulador financiero de costos de siniestros
├── docs/                                     	# Documentos del proyecto
│   ├── FaseIII.docx                            # Documento explicativo
│   ├── Pipeline Automatizado.pdf               # Documento explicativo
│   ├── Reporte Técnico de Operación.pdf      	# Documento técnico de operación
│   ├── Portafolio Técnico-Estratégico.pptx  	  # Portfolio técnico-estratégico
│   ├── Presentación en video.mp4              	# Simulación de entrevista y presentación profesional en formato de video (MP4)
│   └── evidencias/                                         # Capturas de validación, despliegue y gobernanza
│       ├── 01_github_actions_integracion_continua.png      # Integración continua en GitHub Actions (vista 1)
│       ├── 02_github_actions_integracion_continua.png      # Integración continua en GitHub Actions (vista 2)
│       ├── 03_Ejecutar Pruebas.png                         # Ejecución de pruebas automatizadas
│       ├── 04_health check.png                             # Verificación de estado (health check) de la API
│       ├── 05_Observabilidad contenedor Docker.png         # Logs y carga de recursos en contenedor Docker
│       ├── 06_Despliegue automatizado.png                  # Registro JSON de despliegue automatizado (GitOps)
│       ├── 07_Pruebas interactivas del endpoint de inferencia de la API.png  # Prueba interactiva de inferencia y valuación
│       ├── 08_Descarga tabulador.png                      # Consulta y descarga del tabulador de costos
│       ├── 09_Trazabilidad de auditoria.png                # Bitácoras y trazabilidad de auditoría
│       └── 10_Docker activo.png                          # Estado activo del entorno y contenedor Docker[cite: 7, 13, 14]
├── modelo_vit_siniestros/                     	# Modelo Vision Transformer (ViT) entrenado
│   ├── config.json                           	# Archivo de configuración de la arquitectura ViT
│   ├── model.safetensors                     	# Pesos del modelo optimizados con SafeTensors (Se encuentra en el release Versión 1.0 - Pesos del Modelo ViT y de ahí se lee)
│   └── preprocessor_config.json              	# Configuración del procesador de imágenes
├── tests/                                     	# Pruebas de validación y humo de la API
│   ├── test_api_inference.ipynb              	# Pruebas interactivas del endpoint de inferencia de la API
│   └── test_data_pipeline.ipynb              	# Evidencia de trazabilidad de auditoría para flujo para comprobar si el pipeline de datos pasó los controles antes del despliegue.
├── dashboard_siniestros_real.html      	      # Dashboard interactivo de monitoreo operacional
├── incidents.log                       	      # Registro histórico de alertas e incidentes disparados
├── mlflow.db                           	      # Base de datos SQLite para trazabilidad en MLflow
├── monitoring.log                     		      # Logs detallados de ejecución del sistema de monitoreo
├── Dockerfile                                	# Configuración para la contenerización local
├── README.md                                 	# Documentación del proyecto
└── requirements.txt                          	# Archivo de dependencias y librerías Python
```

## 🚀 Componentes Principales y Stack Tecnológico

1. **Modelo de Visión e Inferencia (`modelo_vit_siniestros/`, `fuentes/modelo_siniestros.py`)**
   * Construido con **PyTorch** y **Hugging Face Transformers** sobre **Vision Transformer** (`google/vit-base-patch16-224`, 14 clases, versión `1.0.0` de referencia con `accuracy` base de `0.86`).
   * Cruza el daño detectado y los atributos del vehículo con `datos/tabulador_costos_siniestros.csv` (390 filas y 7 columnas) para calcular el importe estimativo.

2. **API, Interfaz y Pruebas (`fuentes/main.py`, `fuentes/frontend.py`, `tests/`)**
   * Servicio en **Python** con **FastAPI** (`fuentes.main:app`), **Uvicorn** y `python-multipart`, acompañado de interfaz en `fuentes/frontend.py`, pruebas con `pytest` y *notebooks* compatibles con entorno local y Google Colab (`test_data_pipeline.ipynb`, `test_api_inference.ipynb`).

3. **Configuración, Contenedores y GitOps (`config/deploy_manifest.yaml`, `artifacts/model_registry.json`, `Dockerfile`)**
   * Parametrización declarativa en YAML, trazabilidad de versiones en JSON, contenedorización con Docker (`api-siniestros-vit:latest`) y validaciones automáticas en GitHub Actions ante cambios en `main`.

4. **Monitoreo, Incidentes y Retorno Seguro (`fuentes/monitoring.py`, `fuentes/runbooks.py`, `fuentes/simulate_incidents.py`, `mlflow.db`)**
   * Seguimiento de métricas, confianza, latencia (`< 1500 ms` objetivo) y cumplimiento de SLOs, registro en `mlflow.db`, `monitoring.log` e `incidents.log`, y protocolos de mitigación con **retorno seguro** (*rollback*) ante degradaciones.

5. **Visualización (`dashboard_siniestros_real.html`)**
   * Tablero interactivo para inspeccionar métricas de ejecución, tabulador de costos y bitácoras de monitoreo e incidentes.

## ⚙️ Instalación y Ejecución

1. **Clonar el repositorio e ingresar al directorio:**
   ```bash
   git clone https://github.com/jaramirezes/FaseIII.git
   cd FaseIII
   ```

2. **Instalar las dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Ejecutar pruebas, API y flujos operativos:**
   * Pruebas automatizadas:
     ```bash
     pytest tests/
     ```
   * Levantar la API y revisar documentación interactiva (`/docs`):
     ```bash
     uvicorn fuentes.main:app --reload
     ```
   * Simulación de incidentes y validación de monitoreo:
     ```bash
     python fuentes/simulate_incidents.py
     python fuentes/monitoring.py
     ```
   * Notebooks de validación y pruebas: ejecutar `fuentes/Actividad8.ipynb`, `fuentes/validar_y_desplegar_gitops.ipynb`, `tests/test_data_pipeline.ipynb` y `tests/test_api_inference.ipynb` en entorno local o Google Colab.

4. **Visualizar el dashboard:** abre `dashboard_siniestros_real.html` en un navegador web moderno.

## 📄 Documentación y Entregables (`/docs`)

Para revisar el detalle estratégico, técnico, operativo y de evidencias del proyecto, consulta los archivos en `docs/`:
* `FaseIII.docs`
* `Pipeline Automatizado.pdf`
* `Reporte Técnico de Operación.pdf`
* `Portafolio Técnico-Estratégico.pptx`
* `Presentación en video`
