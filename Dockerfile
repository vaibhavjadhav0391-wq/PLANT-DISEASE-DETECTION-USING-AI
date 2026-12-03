FROM python:3.11-slim

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    libglib2.0-0 libgl1 \
    && rm -rf /var/lib/apt/lists/*

COPY requirements-render.txt .
RUN pip install --no-cache-dir -r requirements-render.txt

COPY backend ./backend
COPY model ./model
COPY reports ./reports
COPY severity ./severity
COPY weather ./weather
COPY knowledge_base ./knowledge_base
COPY scripts ./scripts
RUN mkdir -p website/static/uploads website/static/reports /app/.hf_cache \
    && chmod -R 777 /app/website /app/.hf_cache /app/model

RUN python scripts/download_india_model.py

ENV ENABLE_INDIA_MODEL=true
ENV HF_HOME=/app/.hf_cache
EXPOSE 7860

CMD ["uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "7860"]
