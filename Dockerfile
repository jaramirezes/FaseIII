FROM python:3.10-slim

WORKDIR /app

# 1. Dependencias del sistema (compilación + curl y certificados para descargar el release)
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    curl \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# 2. Dependencias de Python
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 3. Código de la aplicación, datos y archivos de configuración del modelo
COPY fuentes/ ./fuentes/
COPY datos/ ./datos/
COPY modelo_vit_siniestros/ ./modelo_vit_siniestros/

# 4. Descargar los pesos del modelo (327 MB) desde GitHub Releases v1.0.0
#    y validar que el archivo descargado tenga tamaño real (> 100 MB)
RUN mkdir -p /app/modelo_vit_siniestros \
    && curl -fL --retry 3 --retry-delay 2 \
       "https://github.com/jaramirezes/FaseIII/releases/download/v1.0.0/model.safetensors" \
       -o /app/modelo_vit_siniestros/model.safetensors \
    && ls -lh /app/modelo_vit_siniestros/model.safetensors \
    && test "$(stat -c%s /app/modelo_vit_siniestros/model.safetensors)" -gt 100000000

# 5. Directorio del modelo disponible para la aplicación
ENV MODEL_DIR=/app/modelo_vit_siniestros

EXPOSE 8000

# Ajusta el módulo si tu app FastAPI está en otro archivo (p. ej. fuentes.main:app o fuentes.api:app)
CMD ["uvicorn", "fuentes.main:app", "--host", "0.0.0.0", "--port", "8000"]